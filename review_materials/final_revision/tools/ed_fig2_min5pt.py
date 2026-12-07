"""Raise every text run below 5 pt in Extended Data Fig. 2 (vipa_paper/figs/fige6.pdf) to 5 pt
without moving anything else. Only the Tm (text matrix) operators of the affected runs change.

usage: python ed_fig2_min5pt.py <in.pdf> <out.pdf>
(input: the version before this change, git show 2fff403:vipa_paper/figs/fige6.pdf)

Small runs are grouped (consecutive Tm runs inside one text object, all below 5 pt):
  * bold single digits (atom numbers in panel c): scaled about the centre of the glyph's em box;
  * the exponent i Delta_ac t of e^{i Delta_ac t} (contains the 2.9 pt sub-subscript): superscript runs
    -> 6 pt, the sub-subscript 'ac' -> 5 pt and dropped 1.8 pt below the superscript baseline, re-laid
    out left to right; the expression (base 'e', exponent, |e><e|) is shifted left by half its growth
    so it stays centred in its box (the 'shelving' title, positioned relative to it, does not move);
  * everything else (kets |0>, |1>, |e>; subscripts of phi, nu, R, FSR, 90 deg): the group is scaled by
    5 pt / (its smallest run) about its left end and vertical centre.
"""
import re
import sys

import fitz

TARGET = 5.02  # pt, slightly above 5 so that no run reports 4.99
EXP_SIZE = 6.0  # pt, superscript of e^{i Delta_ac t} (base 'e' is 7.5 pt)
SUB_DROP = 0.3 * EXP_SIZE  # pt, baseline drop of the sub-subscript 'ac' below the superscript baseline
KET_SPREAD = 0.36  # pt, |1> up and |0> down, so the stacked kets keep their original ~0.8 pt gap
src, dst = sys.argv[1], sys.argv[2]
doc = fitz.open(src)
page = doc[0]
(xref,) = page.get_contents()
s = doc.xref_stream(xref).decode("latin-1")

K = 4.51 / 4.502254  # page CTM scale (reported span size / Tm scale)
NUM = r"(-?[\d.]+)"
TM = re.compile(r"%s 0 0 %s %s %s Tm" % (NUM, NUM, NUM, NUM))


def fmt(v):
    return ("%.6f" % v).rstrip("0").rstrip(".")


def groups(idx):
    g = []
    for i in idx:
        if g and i == g[-1][-1] + 1:
            g[-1].append(i)
        else:
            g.append([i])
    return g


log, out = [], []
for m in re.finditer(r"BT\n.*?\nET", s, re.S):
    blk = m.group(0)
    tms = list(TM.finditer(blk))
    vals = [tuple(float(x) for x in t.groups()) for t in tms]
    shows = [blk[t.end():(tms[i + 1].start() if i + 1 < len(tms) else len(blk))] for i, t in enumerate(tms)]
    small = [i for i, v in enumerate(vals) if v[0] * K < 4.995]
    if not small:
        continue
    new, td_fix = {}, {}
    for g in groups(small):
        sizes = [vals[i][0] * K for i in g]
        text = " ".join(shows[i].strip().replace("\n", " ") for i in g)
        if len(g) == 1 and re.search(r"/f-0-0 1 Tf\s*\(\d\)Tj", shows[g[0]]) or (
                len(g) == 1 and len(tms) == 1 and "/f-0-0" in blk and re.search(r"\(\d\)Tj", blk)):
            a, d, e, f = vals[g[0]]
            S = TARGET / (a * K)
            cx, cy = e + 0.555 * a / 2, f + 0.25 * d  # d < 0: y axis points down
            new[g[0]] = (a * S, d * S, cx - S * (cx - e), cy - S * (cy - f))
            log.append("atom number   %.2f -> %.2f pt   %s" % (sizes[0], TARGET, text[-6:]))
        elif min(sizes) < 3.5:
            # exponent of e^{i Delta_ac t}: superscript runs -> EXP_SIZE, sub-subscript 'ac' -> 5 pt and
            # SUB_DROP below the superscript baseline, so that it still reads as a subscript; laid out
            # left to right, then the whole expression (base 'e', exponent, |e><e|) is shifted left by
            # half of its growth so that it stays centred in its box.
            base = vals[g[0]]
            x = base[2]
            for j, i in enumerate(g):
                a, d, e, f = vals[i]
                is_sub = a * K < 3.5
                S = (TARGET if is_sub else EXP_SIZE) / (a * K)
                e2 = x if j else e
                f2 = base[3] + SUB_DROP if is_sub else f  # y axis points down
                nxt = vals[i + 1][2] if i + 1 < len(vals) else e
                x = e2 + (nxt - e) * S
                new[i] = [a * S, d * S, e2, f2]
                log.append("exponent run  %.2f -> %.2f pt   %s" % (a * K, a * S * K, shows[i].strip().replace("\n", " ")[:24]))
            k = g[-1] + 1  # |e><e|, right of the exponent
            growth = x - vals[k][2]
            L = growth / 2
            for i in g:
                new[i][2] -= L
            a, d, e, f = vals[k]
            new[k] = [a, d, e + growth - L, f]
            kb = k + 1  # base 'e' of the exponential (left of the exponent, same text object)
            if kb < len(vals) and vals[kb][2] < vals[g[0]][2]:
                a, d, e, f = vals[kb]
                new[kb] = [a, d, e - L, f]
                # the next Td is relative to this Tm: compensate so that later text does not move
                seg = shows[kb]
                mt = re.search(r"(-?[\d.]+) (-?[\d.]+) Td", seg)
                if mt:
                    tx = float(mt.group(1)) + L / a
                    td_fix[kb] = seg[:mt.start()] + "%s %s Td" % (fmt(tx), mt.group(2)) + seg[mt.end():]
            log.append("              expression grew by %.2f pt (%.2f mm); shifted left by %.2f pt to stay centred" % (growth, growth * 25.4 / 72, L))
        else:
            S = TARGET / min(sizes)
            x0 = vals[g[0]][2]
            yc = vals[g[0]][3] + 0.25 * vals[g[0]][1]
            # the kets |1> and |0> are stacked 5.1 pt apart (z and xOy rotation boxes): enlarged in place,
            # their vertical bars would touch, so |1> moves up and |0> down by half the growth of a bar
            dy = 0.0
            if text.startswith("(|1)Tj"):
                dy = -KET_SPREAD
            elif text.startswith("(|)Tj (0)Tj"):
                dy = KET_SPREAD
            for i in g:
                a, d, e, f = vals[i]
                new[i] = (a * S, d * S, x0 + (e - x0) * S, yc + (f - yc) * S + dy)
            log.append("group x%.3f    %s -> min %.2f pt   %s%s" % (S, "/".join("%.2f" % z for z in sizes), TARGET, text[:40],
                                                               "  (moved %+.2f pt)" % dy if dy else ""))
    b2 = blk
    for i in sorted(set(new) | set(td_fix), reverse=True):
        t = tms[i]
        if i in td_fix:
            end = tms[i + 1].start() if i + 1 < len(tms) else len(blk)
            b2 = b2[:t.end()] + td_fix[i] + b2[end:]
        if i in new:
            a, d, e, f = new[i]
            b2 = b2[:t.start()] + "%s 0 0 %s %s %s Tm" % (fmt(a), fmt(d), fmt(e), fmt(f)) + b2[t.end():]
    out.append((m.start(), m.end(), b2))

for a, b, txt in sorted(out, reverse=True):
    s = s[:a] + txt + s[b:]
doc.update_stream(xref, s.encode("latin-1"))
doc.save(dst)
print("\n".join(log))
print("edited text objects:", len(out))
