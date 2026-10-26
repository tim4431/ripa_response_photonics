% 1. This class can be used for creating letters with UChicago PSD logo at the
%    header
% 2. It is based on the standard Latex document class, letter.cls.
% 3. Required packages are epsfig and ifthen, among a variety of others :)

% Please contact stack exchange to report any problems or bugs! =D

\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{StanfordLetterhead}
\RequirePackage{graphicx}
\RequirePackage{epstopdf}
\RequirePackage{epsfig}
\RequirePackage{ifthen}
\RequirePackage{color}
\RequirePackage{mathptmx}
\RequirePackage{soul}

\DeclareGraphicsExtensions{.eps}
\setul{}{2pt}
\DeclareOption*{\PassOptionsToClass{\CurrentOption}{letter}}
\ProcessOptions
\LoadClass[letterpaper]{letter} % we always use letter paper

\newcommand{\subjectname}{Subject}
\newcommand{\@subject}{}
\newcommand{\subject}[1]{\renewcommand{\@subject}{\subjectname: #1}}


\setlength{\textwidth}{6.875in}
\setlength{\textheight}{8.0in}
\setlength{\topskip}{0.0in}
\setlength{\footskip}{1.0in}
\setlength{\oddsidemargin}{-0.25in}
\setlength{\evensidemargin}{-0.25in}
\setlength{\topmargin}{-0.875in}

\DeclareFixedFont{\xcmrbn}{OT1}{cmr}{b}{n}{10}
\DeclareFixedFont{\xcmrmn}{OT1}{cmr}{m}{n}{10}
\DeclareFixedFont{\ixcmrmn}{OT1}{cmr}{m}{n}{9}
\definecolor{maroon}{rgb}{0.5, 0.0, 0.0}
\definecolor{cardinal}{rgb} {.54902, 0.08235, 0.08235}
\newsavebox{\departmenthead}
\newsavebox{\departmentfoot}
\newsavebox{\emptyfoot}

\sbox{\departmenthead}{
    \begin{tabular*}{\textwidth}
 {@{}l@{\extracolsep{0.0in}}|@{\extracolsep{0.125in}}l@{}}
    \parbox{3.9in}{\raggedright{\vspace{-0.1in}\epsfig{file=assets/SUSig_Seal_Left.eps, height=0.6in}}
    } &
    \parbox[t][1.5in]{4in}{\vspace*{-0.2in}\underline{\makebox[2.85in][l]{\xcmrbn\normalsize\color{cardinal}Departments of Physics \& Applied Physics}}\\
\small
Varian Physics Building Rm 232\\
382 Via Pueblo Mall\\
Stanford, CA 94305\\

Jonathan Simon\\
Joan Reinhart Professor of Physics \& Applied Physics\\
Director, Q-FARM\\
857.928.4132;\,{\color{blue}\underline{\tiny	JONSIMON@STANFORD.EDU}}\\{\tiny\color{blue}\underline{HTTP:// SIMONLAB.STANFORD.EDU}}\\
 }\\
\end{tabular*}
}

\savebox{\departmentfoot}[\textwidth][c]{\ixcmrmn}

\savebox{\emptyfoot}[\textwidth][c]{\ixcmrmn
    \hspace*{\textwidth}
}

% header and footer should be placed only on the first page
\renewcommand{\ps@firstpage}{
    \setlength{\headheight}{1.375in}
    \setlength{\headsep}{0.8in}
    \setlength{\textheight}{8.0in}
    \renewcommand{\@oddhead}{\usebox{\departmenthead}}
    \renewcommand{\@oddfoot}{\usebox{\emptyfoot}}
    \renewcommand{\@evenhead}{}
    \renewcommand{\@evenfoot}{}
}

\renewcommand{\ps@empty}{
    \setlength{\headheight}{1.0in}
    \setlength{\headsep}{0.0in}
    \setlength{\textheight}{9.0in}
    \renewcommand{\@oddhead}{}
    \renewcommand{\@oddfoot}{\usebox{\emptyfoot}}
    \renewcommand{\@evenhead}{}
    \renewcommand{\@evenfoot}{\usebox{\emptyfoot}}
}

\providecommand{\@evenhead}{}
\providecommand{\@oddhead}{}
\providecommand{\@evenfoot}{}
\providecommand{\@oddfoot}{}

\pagestyle{empty}

% we add the subject command to the opening
\renewcommand{\opening}[1]{\thispagestyle{firstpage}%
    \ifx\@empty\fromaddress
        {\raggedleft\@date\par}%
    \else  % home address
        {\raggedleft
            \begin{tabular}{l@{}}\ignorespaces
            \fromaddress \\ *[1\parskip]%
            \@date 
            \end{tabular}\par
        }%
     \fi
     \vspace{1\parskip}%
     {\raggedright \toname \\ \toaddress \par}%
     \vspace{1\parskip}%
     \ifthenelse{\equal{\@subject}{}}{}{\@subject\par}
     \vspace{1\parskip}%
     #1\par\nobreak
}

% we push closing to the right
\renewcommand{\closing}[1]{\par\nobreak\vspace{\parskip}%
    \stopbreaks
    \noindent
    \hspace*{0.0\textwidth}\parbox{0.4\textwidth}{\raggedright
    \ignorespaces #1\\[4\medskipamount]%
	\fromsig
    \strut}%
    \par
}