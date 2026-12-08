"""Shared helpers for the final-revision submission documents.

Reads LaTeX snippets (captions, table cells, the Supplementary Video section)
from vipa_paper/main.tex and vipa_paper/supplement.tex and converts them into
Word runs (python-docx) or Office Math (OMML).

Used by make_extended_data_tables.py, make_inventory.py and
check_submission_docs.py (same folder).  Only a small LaTeX subset is
supported; anything unknown raises an error instead of being dropped.
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field, replace
from pathlib import Path
from xml.sax.saxutils import escape

REPO = Path(__file__).resolve().parents[3]
PAPER = REPO / 'vipa_paper'
SUBMISSION = REPO / 'submission' / 'upload'  # exactly the files to upload (build_submission.py)

# Printed numbers of the Extended Data items <- LaTeX labels (CLAUDE.md,
# "Final revision"; floats ordered by first citation on 2026-12-04).
ED_FIG_NUMBERS = {
    'efig:fige7': 1,  # device comparison schematic
    'efig:fige6': 2,  # RIPA-controlled quantum computer
    'efig:fige1': 3,  # detailed setup schematic
    'efig:fige2': 4,  # SLM phase calibration
    'efig:fige3': 5,  # scanning photodetector
    'efig:fige4': 6,  # simulations
    'efig:fige5': 7,  # efficiency / linewidth tradeoff
}
ED_TABLE_NUMBERS = {'tab:comparison': 1, 'tab:tabe1': 2}
MAIN_FIG_NUMBERS = {'fig:fig1': 1, 'fig:fig2': 2, 'fig:fig3': 3, 'fig:fig4': 4}


def import_docx(pylib: str | None = None):
    """Import python-docx, optionally from an extra directory (--pylib); otherwise the environment's own
    copy, then the git-ignored <repo>/.pylib (filled with: python -m pip install --target .pylib python-docx)."""
    if pylib:
        sys.path.insert(0, pylib)
    try:
        import docx  # noqa: F401
    except ImportError:
        local = Path(__file__).resolve().parents[3] / '.pylib'
        if not pylib and local.is_dir():
            sys.path.insert(0, str(local))
        try:
            import docx  # noqa: F401
        except ImportError:
            sys.exit('python-docx is required: python -m pip install --target .pylib python-docx '
                     '(from the repository root), or pass --pylib DIR')
    return docx


# ---------------------------------------------------------------- LaTeX source

_COMMENT_RE = re.compile(r'(?<!\\)%.*')


def strip_comments(text: str) -> str:
    return '\n'.join(_COMMENT_RE.sub('', line) for line in text.split('\n'))


def read_tex(path: Path) -> str:
    return strip_comments(Path(path).read_text(encoding='utf-8'))


def simple_macros(text: str) -> dict[str, str]:
    """Zero-argument text macros (\\def\\ripa{...}, \\newcommand{\\X}{...})."""
    macros: dict[str, str] = {}
    for m in re.finditer(r'\\def\\([A-Za-z]+)\{([^{}]*)\}', text):
        macros[m.group(1)] = m.group(2)
    for m in re.finditer(r'\\newcommand\{?\\([A-Za-z]+)\}?\{([^{}]*)\}', text):
        macros.setdefault(m.group(1), m.group(2))
    return macros


def read_group(s: str, i: int) -> tuple[str, int]:
    """s[i] == '{': return (content, index after the closing brace)."""
    if s[i] != '{':
        raise ValueError('expected { at %d: %r' % (i, s[i:i + 40]))
    depth = 0
    j = i
    while j < len(s):
        c = s[j]
        if c == '\\':
            j += 2
            continue
        if c == '{':
            depth += 1
        elif c == '}':
            depth -= 1
            if depth == 0:
                return s[i + 1:j], j + 1
        j += 1
    raise ValueError('unbalanced braces from %d: %r' % (i, s[i:i + 60]))


def skip_ws(s: str, i: int) -> int:
    while i < len(s) and s[i] in ' \t\r\n':
        i += 1
    return i


def find_float(text: str, label: str) -> str | None:
    """Return the figure/table environment that contains \\label{label}."""
    k = text.find('\\label{%s}' % label)
    if k < 0:
        return None
    starts = list(re.finditer(r'\\begin\{(figure\*?|table\*?)\}', text[:k]))
    if not starts:
        raise ValueError('no float around \\label{%s}' % label)
    m = starts[-1]
    end_tag = '\\end{%s}' % m.group(1)
    end = text.find(end_tag, k)
    if end < 0:
        raise ValueError('unterminated float for %s' % label)
    return text[m.start():end + len(end_tag)]


def find_float_in(sources: list[tuple[Path, str]], label: str) -> tuple[Path, str]:
    for path, text in sources:
        env = find_float(text, label)
        if env is not None:
            return path, env
    raise SystemExit('label %s not found in %s' % (label, ', '.join(str(p) for p, _ in sources)))


def float_caption(env: str) -> str:
    k = env.find('\\caption')
    if k < 0:
        raise ValueError('float without caption')
    i = skip_ws(env, k + len('\\caption'))
    if env[i] == '[':
        i = env.index(']', i) + 1
        i = skip_ws(env, i)
    content, _ = read_group(env, i)
    return content


def parse_aux(path: Path) -> tuple[dict[str, str], dict[str, str]]:
    """(labels, bibcites) from a LaTeX .aux file; empty dicts if missing."""
    labels: dict[str, str] = {}
    cites: dict[str, str] = {}
    if not Path(path).exists():
        return labels, cites
    text = Path(path).read_text(encoding='utf-8', errors='replace')
    for m in re.finditer(r'\\newlabel\{([^}]*)\}\{\{([^}]*)\}', text):
        labels[m.group(1)] = m.group(2)
    for m in re.finditer(r'\\bibcite\{([^}]*)\}\{\{([^}]*)\}', text):
        cites[m.group(1)] = m.group(2)
    return labels, cites


def label_numbers(aux_labels: dict[str, str], warn=print) -> dict[str, str]:
    """Label -> printed number. Extended Data numbers come from the fixed
    mapping above; main-text figures and equations from main.aux."""
    out = dict(aux_labels)
    for table in (ED_FIG_NUMBERS, ED_TABLE_NUMBERS, MAIN_FIG_NUMBERS):
        for lab, num in table.items():
            if lab in aux_labels and aux_labels[lab] != str(num):
                warn('WARNING: main.aux prints %s as %s, mapping says %d (stale build?)'
                     % (lab, aux_labels[lab], num))
            out[lab] = str(num)
    return out


def main_tex_metadata(tex: str) -> dict[str, str]:
    title, _ = read_group(tex, tex.index('\\title') + len('\\title'))
    # expand argument-free macros defined in the file, e.g. \def\ripa{Re-Imaging Phased Array}
    for d in re.finditer(r'^[ \t]*\\def\\([A-Za-z]+)(?=\{)', tex, re.M):
        body, _ = read_group(tex, d.end())
        title = re.sub(r'\\%s(?![A-Za-z])(?:\{\})?' % d.group(1), lambda _m: body, title)
    m = re.search(r'\\author\{([^}]*)\}\s*(?:\\thanks\{[^}]*\}\s*)?\\email(?:\[[^\]]*\])?\{([^}]*)\}', tex)
    # author names may carry marks such as \equalcontrib: drop LaTeX commands from the name
    name = re.sub(r'\\[A-Za-z]+(\{[^}]*\})?', '', m.group(1)).strip() if m else ''
    return {'title': ' '.join(title.split()),
            'corresponding_author': name,
            'corresponding_email': m.group(2).strip() if m else ''}


# ------------------------------------------------------------------ data types

@dataclass
class Run:
    text: str
    bold: bool = False
    italic: bool = False
    vert: str | None = None  # 'sub' | 'sup' | None

    def fmt(self):
        return (self.bold, self.italic, self.vert)


@dataclass(frozen=True)
class TStyle:
    bold: bool = False
    italic: bool = False
    vert: str | None = None


@dataclass
class Atom:
    kind: str                    # ord bin rel open close punct op space group
    text: str = ''
    italic: bool = False
    bold: bool = False
    upright: bool = False        # explicit roman (\mathrm, \text, upright Greek)
    children: list = field(default_factory=list)
    sub: list | None = None
    sup: list | None = None


GREEK = {
    'alpha': 'α', 'beta': 'β', 'gamma': 'γ', 'delta': 'δ', 'epsilon': 'ϵ', 'varepsilon': 'ε',
    'zeta': 'ζ', 'eta': 'η', 'theta': 'θ', 'vartheta': 'ϑ', 'iota': 'ι', 'kappa': 'κ',
    'lambda': 'λ', 'mu': 'μ', 'nu': 'ν', 'xi': 'ξ', 'pi': 'π', 'rho': 'ρ', 'sigma': 'σ',
    'tau': 'τ', 'upsilon': 'υ', 'phi': 'ϕ', 'varphi': 'φ', 'chi': 'χ', 'psi': 'ψ', 'omega': 'ω',
    'Gamma': 'Γ', 'Delta': 'Δ', 'Theta': 'Θ', 'Lambda': 'Λ', 'Xi': 'Ξ', 'Pi': 'Π',
    'Sigma': 'Σ', 'Phi': 'Φ', 'Psi': 'Ψ', 'Omega': 'Ω', 'upmu': 'μ',
}
# Greek letters that are never italic here: unit prefixes and capitals.
UPRIGHT_GREEK = {'mu', 'upmu'} | {k for k in GREEK if k[0].isupper()}
MATH_BIN = {'times': '×', 'cdot': '·', 'pm': '±', 'mp': '∓', 'otimes': '⊗'}
MATH_REL = {'sim': '∼', 'approx': '≈', 'simeq': '≃', 'equiv': '≡', 'propto': '∝',
            'rightarrow': '→', 'to': '→', 'leftarrow': '←', 'Rightarrow': '⇒',
            'leftrightarrow': '↔', 'leq': '≤', 'le': '≤', 'geq': '≥', 'ge': '≥',
            'll': '≪', 'gg': '≫', 'gtrsim': '≳', 'lesssim': '≲', 'neq': '≠', 'ne': '≠',
            'in': '∈', 'mapsto': '↦'}
MATH_OP = {'sum': '∑', 'prod': '∏', 'int': '∫'}
MATH_ORD = {'infty': '∞', 'partial': '∂', 'nabla': '∇', 'hbar': 'ℏ', 'ell': 'ℓ',
            'prime': '′', 'dots': '…', 'ldots': '…', 'cdots': '⋯', 'circ': '∘',
            'heartsuit': '♡', '%': '%', '#': '#', '&': '&', '$': '$'}
MATH_OPEN = {'langle': '⟨', '{': '{', 'lbrace': '{'}
MATH_CLOSE = {'rangle': '⟩', '}': '}', 'rbrace': '}'}
MATH_SPACE = {',': ' ', ';': ' ', ':': ' ', ' ': ' ', 'quad': ' ', 'qquad': ' ',
              'enspace': ' ', 'thinspace': ' '}
MATH_IGNORE = {'left', 'right', 'big', 'Big', 'bigl', 'bigr', 'Bigl', 'Bigr', '!',
               'displaystyle', 'textstyle', 'limits', 'nolimits'}

TEXT_GROUP = {  # command{...} -> style change
    'textbf': dict(bold=True), 'mathbf': dict(bold=True), 'textit': dict(italic=True),
    'emph': dict(italic=True), 'textsl': dict(italic=True), 'textrm': {}, 'textup': {},
    'textnormal': {}, 'review': {}, 'mbox': {}, 'text': {}, 'hbox': {},
    'textsuperscript': dict(vert='sup'), 'textsubscript': dict(vert='sub'),
}
TEXT_SWITCH = {'bf': dict(bold=True), 'bfseries': dict(bold=True), 'it': dict(italic=True),
               'itshape': dict(italic=True), 'em': dict(italic=True)}
TEXT_IGNORE = {'raggedright', 'centering', 'footnotesize', 'small', 'scriptsize',
               'normalsize', 'noindent', 'par', 'hfill', 'protect', 'nobreak',
               'FloatBarrier', 'leavevmode', 'unskip', 'relax', 'phantomsection',
               'raggedleft', 'flushleft'}
TEXT_CHARS = {'%': '%', '&': '&', '_': '_', '#': '#', '$': '$', '{': '{', '}': '}',
              ',': ' ', ' ': ' ', ';': ' ', ':': ' ', '\\': ' ', 'quad': ' ',
              'qquad': ' ', 'textmu': 'μ', 'textdegree': '°', 'ldots': '…', 'dots': '…',
              'textendash': '–', 'textemdash': '—', 'S': '§'}


def read_cmd(s: str, i: int) -> tuple[str, int]:
    """s[i] == '\\': return (name, index after it). Control words eat the
    spaces that follow them (as TeX does)."""
    j = i + 1
    if j < len(s) and s[j].isalpha():
        while j < len(s) and s[j].isalpha():
            j += 1
        name = s[i + 1:j]
        return name, skip_ws(s, j)
    return s[j:j + 1], j + 1


class Converter:
    """LaTeX snippet -> list[Run] (or math atoms -> OMML)."""

    def __init__(self, labels: dict[str, str], cites: dict[str, str], macros: dict[str, str],
                 cite_style: str = 'brackets', warn=print):
        self.labels = labels
        self.cites = cites
        self.macros = macros
        self.cite_style = cite_style
        self.warn = warn
        self.cited_keys: list[str] = []
        self.refs_used: list[str] = []

    # ------------------------------------------------------------ text mode
    def runs(self, latex: str) -> list[Run]:
        out: list[Run] = []
        self._text(latex, TStyle(), out)
        return normalize_runs(out)

    def _emit(self, out, text, style: TStyle):
        out.append(Run(text, style.bold, style.italic, style.vert))

    def _text(self, s: str, style: TStyle, out: list[Run]):
        i = 0
        n = len(s)
        while i < n:
            c = s[i]
            if c == '\\':
                name, j = read_cmd(s, i)
                i, style = self._text_cmd(name, s, j, style, out)
            elif c == '{':
                content, i = read_group(s, i)
                self._text(content, style, out)
            elif c == '}':
                raise ValueError('unbalanced } in %r' % s[max(0, i - 40):i + 10])
            elif c == '$':
                j = i + 1
                while True:
                    j = s.index('$', j)
                    if s[j - 1] != '\\':
                        break
                    j += 1
                atoms = self.math_atoms(s[i + 1:j])
                self.math_runs(atoms, style, out)
                i = j + 1
            elif c == '~':
                self._emit(out, ' ', style)
                i += 1
            elif c in ' \t\r\n':
                self._emit(out, ' ', style)
                i = skip_ws(s, i)
            elif s.startswith('---', i):
                self._emit(out, '—', style)
                i += 3
            elif s.startswith('--', i):
                self._emit(out, '–', style)
                i += 2
            elif s.startswith('``', i):
                self._emit(out, '“', style)
                i += 2
            elif s.startswith("''", i):
                self._emit(out, '”', style)
                i += 2
            elif c == '`':
                self._emit(out, '‘', style)
                i += 1
            elif c == "'":
                self._emit(out, '’', style)
                i += 1
            elif c in '^_&':
                raise ValueError('unexpected %r in text mode: %r' % (c, s[max(0, i - 30):i + 30]))
            else:
                self._emit(out, c, style)
                i += 1

    def _text_cmd(self, name: str, s: str, i: int, style: TStyle, out):
        if name in TEXT_GROUP:
            content, i = read_group(s, i)
            self._text(content, replace(style, **TEXT_GROUP[name]), out)
            return i, style
        if name in TEXT_SWITCH:
            if i < len(s) and s[i] == '{':
                content, i = read_group(s, i)
                self._text(content, replace(style, **TEXT_SWITCH[name]), out)
                return i, style
            return i, replace(style, **TEXT_SWITCH[name])
        if name in TEXT_IGNORE:
            return i, style
        if name in TEXT_CHARS:
            self._emit(out, TEXT_CHARS[name], style)
            return i, style
        if name in ('ref', 'eqref'):
            lab, i = read_group(s, i)
            if lab not in self.labels:
                raise SystemExit('unresolved \\ref{%s}' % lab)
            self.refs_used.append(lab)
            num = self.labels[lab]
            self._emit(out, '(%s)' % num if name == 'eqref' else num, style)
            return i, style
        if name in ('cite', 'citep', 'citet'):
            keys, i = read_group(s, i)
            self._cite([k.strip() for k in keys.split(',') if k.strip()], style, out)
            return i, style
        if name in ('label', 'hspace', 'vspace', 'hspace*', 'vspace*'):
            _, i = read_group(s, i)
            return i, style
        if name in self.macros:
            self._text(self.macros[name], style, out)
            return i, style
        if name in GREEK:  # \textgreek-style use outside math is not expected
            raise ValueError('Greek letter \\%s outside math' % name)
        raise ValueError('unsupported text command \\%s near %r' % (name, s[max(0, i - 40):i + 20]))

    def _cite(self, keys: list[str], style: TStyle, out: list[Run]):
        nums = []
        for k in keys:
            if k not in self.cites:
                raise SystemExit(
                    'citation key %s has no number in main.aux; rebuild main.tex (the reference '
                    'must stay in the reference list of the main file, see the Inventory '
                    'instructions) before regenerating' % k)
            self.cited_keys.append(k)
            nums.append(int(self.cites[k]))
        text = compress_numbers(sorted(set(nums)))
        if self.cite_style == 'superscript':
            while out and out[-1].text.endswith(' '):
                out[-1].text = out[-1].text.rstrip(' ')
                if not out[-1].text:
                    out.pop()
            out.append(Run(text.replace(', ', ','), style.bold, False, 'sup'))
        else:
            # citation numbers are never bold, even inside \textbf
            out.append(Run('[%s]' % text, False, False, style.vert))

    # ------------------------------------------------------------ math mode
    def math_atoms(self, s: str) -> list[Atom]:
        return self._math_seq(s, bold=False, upright=False)

    def _math_seq(self, s: str, bold: bool, upright: bool) -> list[Atom]:
        atoms: list[Atom] = []
        i = 0
        n = len(s)
        while i < n:
            c = s[i]
            if c in ' \t\r\n':
                i += 1
            elif c == '~':
                atoms.append(Atom('space', ' '))
                i += 1
            elif c == '{':
                content, i = read_group(s, i)
                atoms.append(Atom('group', children=self._math_seq(content, bold, upright)))
            elif c in '^_':
                i = skip_ws(s, i + 1)
                if s[i] == '{':
                    arg_src, i = read_group(s, i)
                elif s[i] == '\\':
                    name, j = read_cmd(s, i)
                    arg_src = s[i:j].rstrip()
                    i = j
                else:
                    arg_src = s[i]
                    i += 1
                arg_clean = arg_src.strip()
                if c == '^' and arg_clean in ('\\circ', '\\prime'):
                    atoms.append(Atom('ord', '°' if arg_clean == '\\circ' else '′', bold=bold))
                    continue
                arg = self._math_seq(arg_src, bold, upright)
                if not atoms or atoms[-1].kind == 'space' or (
                        c == '_' and atoms[-1].sub is not None) or (
                        c == '^' and atoms[-1].sup is not None):
                    atoms.append(Atom('ord', ''))
                if c == '_':
                    atoms[-1].sub = arg
                else:
                    atoms[-1].sup = arg
            elif c.isalpha():
                atoms.append(Atom('ord', c, italic=not upright, bold=bold, upright=upright))
                i += 1
            elif c.isdigit() or (c == '.' and i + 1 < n and s[i + 1].isdigit()):
                j = i
                while j < n and (s[j].isdigit() or s[j] == '.'):
                    j += 1
                atoms.append(Atom('ord', s[i:j], bold=bold))
                i = j
            elif c in '+-*':
                atoms.append(Atom('bin', {'+': '+', '-': '−', '*': '∗'}[c], bold=bold))
                i += 1
            elif c in '=<>':
                atoms.append(Atom('rel', c, bold=bold))
                i += 1
            elif c in '([':
                atoms.append(Atom('open', c, bold=bold))
                i += 1
            elif c in ')]':
                atoms.append(Atom('close', c, bold=bold))
                i += 1
            elif c in ',;':
                atoms.append(Atom('punct', c, bold=bold))
                i += 1
            elif c in "/|!.:'":
                atoms.append(Atom('ord', '′' if c == "'" else c, bold=bold))
                i += 1
            elif c == '\\':
                name, j = read_cmd(s, i)
                i = j
                if name in GREEK:
                    up = upright or name in UPRIGHT_GREEK
                    atoms.append(Atom('ord', GREEK[name], italic=not up, bold=bold, upright=up))
                elif name in MATH_BIN:
                    atoms.append(Atom('bin', MATH_BIN[name], bold=bold))
                elif name in MATH_REL:
                    atoms.append(Atom('rel', MATH_REL[name], bold=bold))
                elif name in MATH_OP:
                    atoms.append(Atom('op', MATH_OP[name], bold=bold))
                elif name in MATH_ORD:
                    atoms.append(Atom('ord', MATH_ORD[name], bold=bold))
                elif name in MATH_OPEN:
                    atoms.append(Atom('open', MATH_OPEN[name], bold=bold))
                elif name in MATH_CLOSE:
                    atoms.append(Atom('close', MATH_CLOSE[name], bold=bold))
                elif name in MATH_SPACE:
                    atoms.append(Atom('space', ' '))
                elif name in MATH_IGNORE:
                    pass
                elif name in ('mathrm', 'rm', 'operatorname', 'mathup'):
                    if i < n and s[i] == '{':
                        content, i = read_group(s, i)
                        atoms.append(Atom('group', children=self._math_seq(content, bold, True)))
                    else:
                        upright = True
                elif name in ('text', 'textrm', 'mbox', 'textup'):
                    content, i = read_group(s, i)
                    for r in self.runs(content):
                        if r.text.strip() == '':
                            atoms.append(Atom('space', ' '))
                        else:
                            atoms.append(Atom('ord', r.text, bold=bold or r.bold, upright=True))
                elif name in ('bf', 'mathbf', 'boldsymbol', 'bm'):
                    if i < n and s[i] == '{':
                        content, i = read_group(s, i)
                        atoms.append(Atom('group', children=self._math_seq(content, True, upright)))
                    else:
                        bold = True
                elif name == 'frac':
                    num, i = read_group(s, skip_ws(s, i))
                    den, i = read_group(s, skip_ws(s, i))
                    atoms.append(Atom('group', children=self._math_seq(num, bold, upright)))
                    atoms.append(Atom('ord', '/', bold=bold))
                    atoms.append(Atom('group', children=self._math_seq(den, bold, upright)))
                elif name in self.macros:
                    atoms.extend(self._math_seq(self.macros[name], bold, upright))
                else:
                    raise ValueError('unsupported math command \\%s in %r' % (name, s))
            else:
                atoms.append(Atom('ord', c, bold=bold))
                i += 1
        return atoms

    def math_runs(self, atoms: list[Atom], style: TStyle, out: list[Run], level: int = 0):
        """Math atoms -> runs with text-style spacing around binary operators
        and relations (no space after a relation that opens the formula,
        e.g. '∼1 ms', '>40%')."""
        prev = None
        prev_bold = False
        seq = [a for a in atoms]
        for idx, a in enumerate(seq):
            kind = a.kind
            if kind == 'space':
                if level == 0:  # a space inside bold math stays bold ('44(1) ns')
                    out.append(Run(' ', style.bold or prev_bold, False, style.vert))
                continue
            prev_bold = a.bold or (a.kind == 'group' and any(c.bold for c in a.children))
            if kind == 'bin' and prev in (None, 'bin', 'rel', 'open', 'punct', 'op'):
                kind = 'ord'  # unary sign
            nxt = next((b for b in seq[idx + 1:] if b.kind != 'space'), None)
            if level == 0 and kind in ('bin', 'rel') and prev is not None and prev != 'open':
                out.append(Run(' ', style.bold, False, style.vert))
            vert = style.vert if level == 0 else ('sub' if level < 0 else 'sup')
            if a.kind == 'group':
                self.math_runs(a.children, style, out, level)
            elif a.text:
                out.append(Run(a.text, style.bold or a.bold, a.italic, vert))
            for script, sgn in ((a.sub, -1), (a.sup, 1)):
                if script is None:
                    continue
                if level != 0:
                    self.warn('WARNING: nested sub/superscript flattened: %r' % atoms_text(script))
                sub_style = replace(style, vert='sub' if sgn < 0 else 'sup')
                self.math_runs(script, sub_style, out, sgn if level == 0 else level)
            if level == 0 and nxt is not None:
                if kind == 'bin' or (kind == 'rel' and prev is not None):
                    out.append(Run(' ', style.bold, False, style.vert))
                elif kind == 'punct':
                    out.append(Run(' ', style.bold, False, style.vert))
            prev = kind


def atoms_text(atoms: list[Atom]) -> str:
    parts = []
    for a in atoms:
        parts.append(atoms_text(a.children) if a.kind == 'group' else a.text)
        if a.sub:
            parts.append('_' + atoms_text(a.sub))
        if a.sup:
            parts.append('^' + atoms_text(a.sup))
    return ''.join(parts)


def compress_numbers(nums: list[int]) -> str:
    """[68, 69, 70, 72] -> '68–70, 72' (ranges for three or more)."""
    parts = []
    i = 0
    while i < len(nums):
        j = i
        while j + 1 < len(nums) and nums[j + 1] == nums[j] + 1:
            j += 1
        if j - i >= 2:
            parts.append('%d–%d' % (nums[i], nums[j]))
        else:
            parts.extend(str(x) for x in nums[i:j + 1])
        i = j + 1
    return ', '.join(parts)


def normalize_runs(runs: list[Run]) -> list[Run]:
    """Collapse whitespace across runs, strip the ends, merge equal formats."""
    out: list[Run] = []
    for r in runs:
        text = re.sub(r'\s+', ' ', r.text)
        if not text:
            continue
        if text.startswith(' ') and (not out or out[-1].text.endswith(' ')):
            text = text.lstrip(' ')
            if not text:
                continue
        if out and out[-1].fmt() == r.fmt():
            out[-1].text += text
        else:
            out.append(Run(text, r.bold, r.italic, r.vert))
    while out and not out[0].text.strip():
        out.pop(0)
    if out:
        out[0].text = out[0].text.lstrip()
    while out and not out[-1].text.strip():
        out.pop()
    if out:
        out[-1].text = out[-1].text.rstrip()
    # a space must not be bold/italic/super-/subscript at a format boundary: move it out
    fixed: list[Run] = []
    for r in out:
        if (r.bold or r.italic or r.vert) and r.text.endswith(' ') and r.text.strip():
            fixed.append(Run(r.text.rstrip(' '), r.bold, r.italic, r.vert))
            fixed.append(Run(' '))
        elif (r.bold or r.italic or r.vert) and r.text.startswith(' ') and r.text.strip():
            fixed.append(Run(' '))
            fixed.append(Run(r.text.lstrip(' '), r.bold, r.italic, r.vert))
        else:
            fixed.append(r)
    merged: list[Run] = []
    for r in fixed:
        if merged and merged[-1].fmt() == r.fmt():
            merged[-1].text += r.text
        else:
            merged.append(r)
    return merged


def runs_text(runs: list[Run]) -> str:
    return ''.join(r.text for r in runs)


def split_title(runs: list[Run]) -> tuple[list[Run], list[Run]]:
    """Caption runs -> (title runs, body runs). The title is the leading bold
    text; a full stop right after it belongs to the title sentence."""
    k = 0
    while k < len(runs) and runs[k].bold:
        k += 1
    title = [Run(r.text, r.bold, r.italic, r.vert) for r in runs[:k]]
    body = [Run(r.text, r.bold, r.italic, r.vert) for r in runs[k:]]
    if body and body[0].text.startswith('.'):
        body[0].text = body[0].text[1:]
        if title:
            title[-1].text += '.'
    body = normalize_runs(body)
    title = normalize_runs(title)
    if title:
        title[-1].text = title[-1].text.rstrip('. ').rstrip()
    return title, body


def word_count(text: str) -> int:
    return len(re.findall(r'\S+', text))


# ------------------------------------------------------------------ OMML

M_NS = 'http://schemas.openxmlformats.org/officeDocument/2006/math'
W_NS = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'


def _m_r(a: Atom, size_hp: int, text: str | None = None) -> str:
    t = a.text if text is None else text
    has_letters = any(ch.isalpha() for ch in t)
    sty = None
    if a.bold:
        sty = 'bi' if (a.italic and has_letters) else 'b'
    elif has_letters and not a.italic:
        sty = 'p'
    mrpr = '<m:rPr><m:sty m:val="%s"/></m:rPr>' % sty if sty else ''
    wrpr = ('<w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math"/>'
            '<w:sz w:val="%d"/><w:szCs w:val="%d"/></w:rPr>' % (size_hp, size_hp))
    if t == '⋅' or t == '·':
        t = '⋅'
    return '<m:r>%s%s<m:t>%s</m:t></m:r>' % (mrpr, wrpr, escape(t))


def _omml_seq(atoms: list[Atom], size_hp: int) -> str:
    xml = []
    i = 0
    while i < len(atoms):
        a = atoms[i]
        if a.kind == 'space':
            i += 1
            continue
        if a.kind == 'op' and (a.sub or a.sup):
            rest = atoms[i + 1:]
            xml.append('<m:nary><m:naryPr><m:chr m:val="%s"/><m:limLoc m:val="subSup"/>%s%s'
                       '</m:naryPr><m:sub>%s</m:sub><m:sup>%s</m:sup><m:e>%s</m:e></m:nary>'
                       % (a.text,
                          '' if a.sub else '<m:subHide m:val="1"/>',
                          '' if a.sup else '<m:supHide m:val="1"/>',
                          _omml_seq(a.sub or [], size_hp), _omml_seq(a.sup or [], size_hp),
                          _omml_seq(rest, size_hp)))
            break
        base = _omml_seq(a.children, size_hp) if a.kind == 'group' else (
            _m_r(a, size_hp) if a.text else '')
        if a.sub is not None and a.sup is not None:
            xml.append('<m:sSubSup><m:e>%s</m:e><m:sub>%s</m:sub><m:sup>%s</m:sup></m:sSubSup>'
                       % (base, _omml_seq(a.sub, size_hp), _omml_seq(a.sup, size_hp)))
        elif a.sub is not None:
            xml.append('<m:sSub><m:e>%s</m:e><m:sub>%s</m:sub></m:sSub>'
                       % (base, _omml_seq(a.sub, size_hp)))
        elif a.sup is not None:
            xml.append('<m:sSup><m:e>%s</m:e><m:sup>%s</m:sup></m:sSup>'
                       % (base, _omml_seq(a.sup, size_hp)))
        else:
            xml.append(base)
        i += 1
    return ''.join(xml)


def omml(atoms: list[Atom], size_pt: float) -> str:
    """Inline Office Math (<m:oMath>) for a list of math atoms."""
    hp = int(round(size_pt * 2))
    return '<m:oMath xmlns:m="%s" xmlns:w="%s">%s</m:oMath>' % (M_NS, W_NS, _omml_seq(atoms, hp))


# ------------------------------------------------------------ docx helpers

def add_runs(paragraph, runs: list[Run], size_pt: float | None = None, font: str | None = None,
             force_bold: bool = False):
    from docx.shared import Pt
    for r in runs:
        wr = paragraph.add_run(r.text)
        if r.bold or force_bold:
            wr.bold = True
        if r.italic:
            wr.italic = True
        if r.vert == 'sup':
            wr.font.superscript = True
        elif r.vert == 'sub':
            wr.font.subscript = True
        if size_pt:
            wr.font.size = Pt(size_pt)
        if font:
            wr.font.name = font
    return paragraph


def element_text(el) -> str:
    """Visible text of a WordprocessingML element, including Office Math."""
    parts = []
    for node in el.iter():
        tag = node.tag
        if tag in ('{%s}t' % W_NS, '{%s}t' % M_NS):
            parts.append(node.text or '')
        elif tag == '{%s}chr' % M_NS and node.getparent().tag == '{%s}naryPr' % M_NS:
            parts.append(node.get('{%s}val' % M_NS) or '∫')
        elif tag == '{%s}tab' % W_NS:
            parts.append('\t')
    return ''.join(parts)


def paragraph_runs(p_el) -> list[Run]:
    """w:r children (also inside hyperlinks/sdt) of a paragraph -> Run list."""
    out = []
    for r in p_el.iter('{%s}r' % W_NS):
        rpr = r.find('{%s}rPr' % W_NS)
        bold = italic = False
        vert = None
        if rpr is not None:
            b = rpr.find('{%s}b' % W_NS)
            bold = b is not None and b.get('{%s}val' % W_NS, 'true') not in ('0', 'false')
            it = rpr.find('{%s}i' % W_NS)
            italic = it is not None and it.get('{%s}val' % W_NS, 'true') not in ('0', 'false')
            va = rpr.find('{%s}vertAlign' % W_NS)
            if va is not None:
                v = va.get('{%s}val' % W_NS)
                vert = {'superscript': 'sup', 'subscript': 'sub'}.get(v)
        text = ''.join(t.text or '' for t in r.iter('{%s}t' % W_NS))
        if text:
            out.append(Run(text, bold, italic, vert))
    return out
