"""Write the manuscript in LaTeX from this directory. Python 3.10+."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
HEADER = r"""\documentclass[a4paper,11pt]{article}
\usepackage[top=26mm,bottom=25.5mm,left=26mm,right=26mm,headheight=16pt,headsep=11mm,footskip=14mm]{geometry}
\usepackage[cmex10]{amsmath}
\usepackage{amssymb,booktabs,xcolor,graphicx,fancyhdr,hyperref}
\definecolor{ink}{HTML}{152E47}
\definecolor{slate}{HTML}{445A70}
\definecolor{forest}{HTML}{006851}
\definecolor{rulegray}{HTML}{BDCDCF}
\hypersetup{colorlinks=true,urlcolor=forest,linkcolor=forest,citecolor=forest,
 pdfauthor={elcontemplador},pdftitle={Large prime factors and the natural density of delayed congruences},
 pdfsubject={Research draft on Erdos problem 25},
 pdfdisplaydoctitle=true,bookmarksopen=true}
\urlstyle{same}
\raggedbottom
\setlength{\parskip}{3.8pt plus 1pt minus 1pt}
\setlength{\parindent}{0pt}
\setlength{\emergencystretch}{2.3em}
\clubpenalty=10000 \widowpenalty=10000 \displaywidowpenalty=10000
\setlength{\topsep}{3pt}
\setlength{\itemsep}{1pt}
\setlength{\abovedisplayskip}{6pt plus 1pt minus 2pt}
\setlength{\belowdisplayskip}{6pt plus 1pt minus 2pt}
\setlength{\textfloatsep}{12pt}
\setlength{\intextsep}{10pt}
\renewcommand{\labelitemi}{\textcolor{forest}{\raisebox{.18ex}{\scriptsize$\bullet$}}}
\pagestyle{fancy}\fancyhf{}
\lhead{\sffamily\small\color{ink}\bfseries Number theory \space / \space Erd\H os 25}
\rhead{\sffamily\small\color{slate}Delayed congruences}
\renewcommand{\headrulewidth}{0.35pt}
\lfoot{\small\sffamily\color{slate}elcontemplador\qquad 31 December 2026}
\rfoot{\sffamily\large\bfseries\color{ink}\thepage}
\makeatletter
\renewcommand{\section}{\@startsection{section}{1}{0pt}{-2.0ex plus -.4ex minus -.2ex}{.55ex plus .1ex}{\color{ink}\sffamily\bfseries\large}}
\renewcommand{\subsection}{\@startsection{subsection}{2}{0pt}{-1.6ex plus -.4ex minus -.2ex}{.38ex plus .1ex}{\color{forest}\sffamily\bfseries\normalsize}}
\makeatother
\begin{document}
\color{ink}
\thispagestyle{empty}
\pdfbookmark[0]{Large prime factors}{top}
{\small\bfseries\sffamily\color{forest} NUMBER THEORY \quad / \quad ERD\H OS 25 \hfill 31 DECEMBER 2026}\par\vspace{8pt}
{\LARGE\bfseries Large prime factors and the natural\\[3pt]density of delayed congruences\par}\vspace{6pt}
{\large\bfseries elcontemplador} \quad {\sffamily\color{slate} with OpenAI Codex (GPT-6)}\par\vspace{6pt}
{\color{rulegray}\hrule height .7pt}\vspace{5pt}"""
REVIEW = r"""
\vspace{6pt}
\textcolor{forest}{\bfseries\sffamily PARTIAL RESULT}\qquad
\href{https://erdosproblemaday.com/problem/25}{Erd\H os problem 25}\par
For an increasing sequence of positive moduli, assign one forbidden residue to each modulus $q$. An integer $n$ must avoid it only if $n\ge q$. Does the set of survivors always have logarithmic density?\par
\subsection*{Main result}
Write $v_p(q)$ for the exponent of $p$ in $q$. Fix $r\ge 1$ and $0<\theta<1/2$. Suppose every sufficiently large modulus in the sequence satisfies
\[
  \#\{p\ \text{prime}:p>\exp((\log q)^\theta),\ v_p(q)=1\}\le r .
\]
Then the survivors have natural density equal to the limit of their finite periodic densities. The residues are arbitrary. Smaller primes and primes appearing to higher powers are unrestricted. A version for several residues per modulus is given in Section 1.\par
For example one may take any subfamily of the moduli $dp$ with $p$ prime and $1\le d\le \exp((\log p)^{0.49})$. The number of primes appearing just once in $d$ can grow without bound.\par
\subsection*{How the comparison works}
One projection keeps the small coordinates and a subset of large ones. The second keeps low-conductor characters of the small coordinates. A congruence witnessing a hit survives every completion of its unspecified large digits. This permits charging the Fourier error only on witness classes, and a restriction inequality controls their total weight.\par
\subsection*{Reading guide}
\textbf{Sections 1--4} state and prove the density theorem using three estimates from Appendix B. The general question remains open.\par
\textbf{Appendix A} uses an affine restriction to transfer a switching-lemma bound to arithmetic conductors. It gives a uniform interval length $\exp(C_A(\log D)^2)$ at error $O_A(D^{-A})$ for arbitrary lists of classes with moduli at most $D$.\par
\textbf{Appendix B} proves the weighted estimates. It also gives a shorter sufficient interval at logarithmic accuracy for sparse lists.\par
\textbf{Appendix C} distinguishes the hypotheses from several earlier criteria. References and the scope of the internal checks follow.\par
"""
def inline(line):
    def link(m):
        label, target = m.groups()
        if target in {"INTERVAL.md","WEIGHTED.md","EXAMPLE.md","SPARSE.md"}:
            return {"INTERVAL.md":"Appendix A","WEIGHTED.md":"Appendix B",
                    "EXAMPLE.md":"Appendix C","SPARSE.md":"Sections 1--4"}[target]
        target = target.replace("~",r"\string~").replace("#",r"\#")
        return r'\href{' + target + '}{' + label + '}'
    line = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', link, line)
    line = re.sub(r'\*\*(.+?)\*\*', r'\\textbf{\1}', line)
    line = line.replace("Erdős", r"Erd\H{o}s").replace("§3", "Section 3")
    return line


def paper(file, part):
    rows = (ROOT/file).read_text(encoding="utf-8").splitlines()
    result = []
    mode = ""
    if part:
        result.append(r"\clearpage\section*{Appendix "+part+". "+inline(rows[0][2:])+"}")
    current = []
    def flush():
        if current:
            result.append(inline(" ".join(current))+r"\par")
            current.clear()
    lines = iter(rows[1:])
    for row in lines:
        if row == "$$":
            if current:
                result.append(inline(" ".join(current)))
                current.clear()
            eqn = []
            for item in lines:
                if item == "$$":
                    break
                eqn.append(item)
            else:
                raise ValueError("unclosed formula")
            result.append(r"\["+" ".join(eqn)+r"\]")
            continue
        if row.startswith("### "):
            flush()
            result.append(r"\subsection*{"+inline(row[4:])+"}")
            continue
        if row.startswith("## "):
            flush()
            if not part and row.startswith("## 1."):
                result.append(REVIEW+r"\clearpage")
            title = inline(row[3:])
            result.append((r"\subsection*{" if part else r"\section*{")+title+"}")
            continue
        kind = ("itemize" if row.startswith("* ") else
                "enumerate" if re.match(r"\d+\. ", row) else "")
        if kind != mode:
            flush()
            if mode:
                result.append(r"\end{"+mode+"}")
            if kind:
                result.append(r"\begin{"+kind+"}")
            mode = kind
        if kind:
            result.append(r"\item "+inline(row.split(" ", 1)[1]))
        elif row:
            current.append(row)
        else:
            flush()
    flush()
    if mode:
        result.append(r"\end{"+mode+"}")
    return "\n".join(result)


def references():
    lines = (ROOT/"README.md").read_text(encoding="utf-8")
    records = lines.split("## Relation to previous work")[1].split("## Reproduce")[0]
    out = [r"\clearpage\section*{Related work and sources}"]
    for entry in records.splitlines():
        if entry.startswith("* "):
            out.append(inline(entry[2:])+r"\par")
    out += [r"\subsection*{Provenance and checks}",
            inline(lines.split("## Provenance")[1].strip())+r"\par",
            r"The finite tests use integers and exact fractions. They check the digit map, Fourier identities, restriction norms, weighted pointwise bounds and joint projections. All 61 deliberately altered spectra are rejected. The programs do not certify the limiting claims. Those rest on the written proofs.\par",
            r"\vspace{5pt}\textcolor{forest}{\url{https://github.com/elcontemplador/erdos-25-large-primes}}"]
    return "\n".join(out)


if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv)>1 else Path("density.tex")
    content = [HEADER, paper("SPARSE.md", ""), paper("INTERVAL.md", "A"),
               paper("WEIGHTED.md", "B"), paper("EXAMPLE.md", "C"),
               references(), r"\end{document}"]
    target.write_text("\n".join(content)+"\n", encoding="utf-8")
