import argparse
import re
from pathlib import Path

# The canonical repaired body is maintained as a source fragment.  Later
# phases repaired the generated manuscript directly; reapplying the historical
# draft-core transformations would revert those repairs.  This assembler now
# consumes the repaired fragment and preserves all non-table content.
root = str(Path(__file__).resolve().parent.parent)


def guard_declarations(tex, pdf_text=None):
    """Require the historical declarations in TeX and, when supplied, PDF text."""
    declarations = r"\section*{Declarations}"
    required_tex = (
        declarations,
        r"\noindent\textbf{Funding:}",
        r"\noindent\textbf{Declaration of competing interest:}",
        r"\noindent\textbf{Data and code availability:}",
        r"\section*{Declaration of generative AI and AI-assisted technologies in the manuscript preparation process}",
    )
    for fragment in required_tex:
        assert fragment in tex, "missing declaration fragment in generated TeX: " + fragment
    assert tex.index(declarations) < tex.index(r"\begin{thebibliography}"), \
        "Declarations must precede the bibliography"
    assert "author input required" not in tex.lower(), \
        "author-input marker found in generated TeX"
    assert "https://github.com/arunyadav0307-stack/Skew-Twist" in tex
    assert r"verify\_all.py" in tex
    assert r"examples/phaseA/phaseA\_verify.py" in tex
    assert r"reproduce\_all.py" in tex

    if pdf_text is None:
        return
    normalized_pdf = " ".join(pdf_text.split())
    pdf_lower = normalized_pdf.lower()
    assert "declarations" in pdf_lower, "Declarations heading missing from PDF text"
    for phrase in (
        "funding",
        "competing interest",
        "data and code availability",
        "generative ai",
    ):
        assert phrase in pdf_lower, "missing declaration in PDF text: " + phrase
    assert "author input required" not in pdf_lower, \
        "author-input marker found in PDF text"
    for fragment in ("verify_all.py", "phaseA_verify.py", "reproduce_all.py"):
        assert fragment in normalized_pdf, "missing verification script in PDF text: " + fragment


parser = argparse.ArgumentParser()
parser.add_argument("--guard-only", action="store_true")
parser.add_argument("--pdf-text", type=Path)
parser.add_argument("--tex", type=Path, default=Path(root + "/main_research_paper.tex"))
args = parser.parse_args()
if args.guard_only:
    if args.pdf_text is None:
        parser.error("--guard-only requires --pdf-text")
    guard_declarations(args.tex.read_text(), args.pdf_text.read_text())
    print("DECLARATION_GUARD=PASS (exact TeX and PDF text)")
    raise SystemExit(0)

body = open(root + '/build/manuscript_body.tex').read().rstrip()
phase_a = open(root + '/examples/phaseA/phaseA_section.tex').read().rstrip()

# Insert only the generated Phase A fragment.  The source fragment retains an
# empty marked location immediately after the worked examples; all protected
# theorem/proposition/lemma statements and proof bodies remain untouched.
begin = '% BEGIN PHASE A CONSOLIDATED TABLES'
end = '% END PHASE A CONSOLIDATED TABLES'
pattern = re.compile(re.escape(begin) + r'\n.*?' + re.escape(end), re.S)
assert len(pattern.findall(body)) == 1
assert r'\tiny' not in phase_a
assert 'nine new constructions' not in phase_a
assert phase_a.count(r'\label{tab:consolidated-code-parameters}') == 1
body = pattern.sub(lambda _match: begin + '\n' + phase_a + '\n' + end, body, count=1)

preamble = r"""\documentclass[preprint,12pt]{elsarticle}

\usepackage[T1]{fontenc}
\usepackage{amsmath,amssymb,amsthm}
\usepackage[hidelinks]{hyperref}

\journal{Finite Fields and Their Applications}
\biboptions{numbers,sort&compress}

\hypersetup{
  pdftitle={R-Valued Coupled Galois Pairings: Dual and Hull Formulas, Regime-A Classification, and Illustrative EAQECC Conversions},
  pdfauthor={Arun Kumar Yadav and Vipin Gupta},
  pdfsubject={Coding theory}
}
\urlstyle{same}
% Keep the journal class measure unchanged.  The two unbreakable displays are
% handled locally in manuscript_body.tex; this modest stretch is only a layout
% aid and does not alter any protected statement or proof text.
\setlength{\emergencystretch}{3em}

% Notation macros (following the style of the source manuscript)
\newcommand{\F}{\mathbb{F}}
\newcommand{\FA}{\mathfrak{A}}
\newcommand{\Fq}{\mathbb{F}_{q}}
\newcommand{\code}{\mathrm{code}}
\newcommand{\rank}{\operatorname{rank}}
\newcommand{\wt}{\operatorname{wt}}
\newcommand{\Hull}{\operatorname{Hull}}

% Number equations and theorem-like statements within sections.
\numberwithin{equation}{section}
\theoremstyle{plain}
\newtheorem{theorem}{Theorem}[section]
\newtheorem{lemma}[theorem]{Lemma}
\newtheorem{proposition}[theorem]{Proposition}
\newtheorem{corollary}[theorem]{Corollary}
\theoremstyle{definition}
\newtheorem{definition}[theorem]{Definition}
\newtheorem{example}[theorem]{Example}
\theoremstyle{remark}
\newtheorem{remark}[theorem]{Remark}

\begin{document}

\begin{frontmatter}
\title{R-Valued Coupled Galois Pairings: Dual and Hull Formulas,
Regime-A Classification, and Illustrative EAQECC Conversions}

\author[inst1]{Arun Kumar Yadav\corref{cor1}}
\ead{arunyadav0307@gmail.com}
\cortext[cor1]{Corresponding author: Arun Kumar Yadav}
\author[inst2]{Vipin Gupta}
\ead{vipin@gurugramuniversity.com}

\affiliation[inst1]{organization={School of Basic and Applied Sciences, K.R. Mangalam University},
            city={Gurugram},
            country={India}}
\affiliation[inst2]{organization={Department of Mathematics, Gurugram University},
            city={Gurugram},
            country={India}}

\begin{abstract}
We define an $R$-valued coupled $\kappa$-Galois pairing for
$\lambda$-quasi-twisted codes over $\FA=\F\times D$, where
$D=\F[v]/\langle v^{2}\rangle$, and prove right-radical hull and
coupling-inclusive Gram formulas, dual formulas, and a Regime-A classification.
For $\kappa=0$, we prove the standard Euclidean conversion to
entanglement-assisted quantum error-correcting codes.  Phase F finite checks
covered 71,660 Regime-A code instances (143,064 code--$\kappa$ evaluations)
with zero failures; a separate run checked 3,000 random codes with zero failures.
For the $q=2,3$ rows, the fixed-$(N,K)$ comparison with the inspected EAQECC
Codetables qubit and qutrit tables shows that they are matched or dominated by
known codes; the $q=4$ and $q=9$ rows were not compared.
\end{abstract}

\begin{keyword}
Galois duality \sep hulls \sep quasi-twisted codes \sep mixed alphabets \sep entanglement-assisted quantum codes \sep LCD codes
\MSC[2020] 94B05 \sep 94B15 \sep 11T71
\end{keyword}
\end{frontmatter}
"""

intro = open(root + '/build/intro.tex').read()
concl = open(root + '/build/conclusion.tex').read()
bib = open(root + '/build/bib.tex').read()


def replace_once(text, old, new, label):
    """Apply one guarded Phase I prose replacement."""
    if text.count(old) != 1:
        raise AssertionError("Phase I replacement guard failed: " + label)
    return text.replace(old, new, 1)


# The Introduction and Conclusion are loaded from their historical fragments.
# Keep those fragments untouched and apply only the authorized Part A prose
# replacements to the strings assembled into the generated manuscript.
intro_replacements = (
    (
        "introduction standard-methods sentence",
        r"""The general $RC$-dimension formula and the Gram formula are adaptations
of standard nondegeneracy and rank--nullity arguments, rather than new general
duality machinery.""",
        r"""The general $RC$-dimension formula and the Gram formula use standard
nondegeneracy and rank--nullity arguments within the stated hypotheses.""",
    ),
    (
        "introduction literature-scope sentence",
        r"""The literature provides the necessary context without suggesting a broader
novelty claim than the proofs support.""",
        r"""The literature is summarized with the exact scope of the proofs in view.""",
    ),
    (
        "contributions framing sentence",
        "The contributions of the paper are stated with these distinctions.",
        "The structural results of the paper are stated with these distinctions.",
    ),
    (
        "contributions slot-symmetry verb",
        r"""(3) Proposition~\ref{prop:slot-symmetry} records equality""",
        r"""(3) Proposition~\ref{prop:slot-symmetry} gives equality""",
    ),
    (
        "contributions structural-result sentence",
        r"""(2) The principal structural contribution is the Regime-A classification in""",
        r"""(2) The principal structural result is the Regime-A classification in""",
    ),
    (
        "contributions scoped-formulation sentence",
        r"""This is a new formulation at most, not a claim of literature priority.""",
        r"""This is a scoped module formulation.""",
    ),
    (
        "contributions illustrative-examples sentence",
        r"""The conversion and its parameter bookkeeping are standard; the
two explicit $\F_{9}$ examples are verified computations, not asserted record
holders.""",
        r"""The conversion and its parameter bookkeeping are standard; the
two explicit $\F_{9}$ examples are illustrative computations.""",
    ),
    (
        "introduction scope-and-limitations paragraph",
        r"""The scope is deliberately explicit.  General results in Sections~2 and 3 are
stated for $\F$-linear codes where the proofs permit this, while the Regime-A
classification requires the $\lambda$-QT/$S$-submodule hypothesis and
irreducibility of $x^{n}-\lambda$.  Regime A does not add freeness,
separability, or $R$-closedness assumptions.  The quantum layer is restricted
to $\kappa=0$.  No broad novelty in LCD codes, Galois duality, hulls, or
quantum-code construction is claimed, and no first-occurrence or optimality
claim is made for the displayed parameter tuples.  The literature comparison
is bounded to the sources examined for this paper; it is not an exhaustive
priority proof.""",
        r"""\noindent\textbf{Scope and limitations.}  General results in Sections~2 and 3 are
stated for $\F$-linear codes where the proofs permit this, while the Regime-A
classification requires the $\lambda$-QT/$S$-submodule hypothesis and
irreducibility of $x^{n}-\lambda$.  Regime A does not add freeness,
separability, or $R$-closedness assumptions, and the quantum layer is restricted
to $\kappa=0$.  Many printed rows have $d_{Q}=1$.  The closest mixed-alphabet
Galois LCD/hull literature (Jose--Sharma, Bajalan et al., and Shukla et al.) is
related work whose exact overlap with Theorem~\ref{thm:regimeA} was not
established; no priority claim is made.  The literature comparison is bounded
to the sources examined for this paper.""",
    ),
    (
        "introduction section-roadmap sentence",
        r"""Section~\ref{sec:eaqecc} treats the Euclidean quantum application and its
examples, and Section~\ref{sec:conclusion} separates the proved consequences
from open directions.""",
        r"""Section~\ref{sec:eaqecc} treats the standard Euclidean conversion and its
illustrative examples, and Section~\ref{sec:conclusion} separates the proved
consequences from open directions.""",
    ),
)
for label, old, new in intro_replacements:
    intro = replace_once(intro, old, new, label)

conclusion_replacements = (
    (
        "conclusion structural-result sentence",
        r"""The principal structural contribution is the Regime-A classification.""",
        r"""The principal structural result is the Regime-A classification.""",
    ),
    (
        "conclusion standard-methods sentence",
        r"""These general
formulas are adaptations of standard nondegeneracy and rank--nullity methods;
no new general duality theory is claimed for them.""",
        r"""These general
formulas use standard nondegeneracy and rank--nullity methods within the
stated hypotheses.""",
    ),
    (
        "conclusion scoped-formulation sentence",
        r"""This is a
scoped module formulation, not a proof of literature priority.""",
        r"""This is a scoped module formulation.""",
    ),
    (
        "conclusion illustrative-examples sentence",
        r"""These are examples and proved family statements, not record
or optimality claims.""",
        r"""These are illustrative examples and proved family statements.""",
    ),
)
for label, old, new in conclusion_replacements:
    concl = replace_once(concl, old, new, label)

# Phase G: apply only the three authorized bibliography corrections here.
# build/bib.tex is the read-only source fragment; each guard requires exactly
# one occurrence so an unexpected source change stops assembly.
bibliography_replacements = (
    (
        r"""\bibitem{TakiEldinTwoSided} R.~F. Taki Eldin,
The two-sided Galois duals of multi-twisted codes,
arXiv:2210.07402 (2022).""",
        r"""\bibitem{TakiEldinTwoSided} R.~F. Taki Eldin,
Two-sided Galois duals of multi-twisted codes,
\emph{Journal of Applied Mathematics and Computing} 69(4) (2023), 3459--3487.
doi:10.1007/s12190-023-01889-1; arXiv:2210.07402.""",
    ),
    (
        r"""\bibitem{BhowmickEtAl} S. Bhowmick, A. Fotue-Tabue, E. Mart{\'i}nez-Moro,
R. Bandi and S. Bagchi,
Do non-free LCD codes over finite commutative Frobenius rings exist?,
arXiv:1901.10836 (2019). doi:10.1007/s10623-019-00713-x.""",
        r"""\bibitem{BhowmickEtAl} S. Bhowmick, A. Fotue-Tabue, E. Mart{\'i}nez-Moro,
R. Bandi and S. Bagchi,
Do non-free LCD codes over finite commutative Frobenius rings exist?,
\emph{Designs, Codes and Cryptography} 88(5) (2020), 825--840.
doi:10.1007/s10623-019-00713-x; arXiv:1901.10836.""",
    ),
    (
        r"""\bibitem{Cao2021} B.~Cao,""",
        r"""\bibitem{Cao2021} M.~Cao,""",
    ),
)
for old_entry, new_entry in bibliography_replacements:
    if bib.count(old_entry) != 1:
        raise AssertionError("authorized bibliography guard did not match exactly once")
    bib = bib.replace(old_entry, new_entry, 1)

# Restore the d001985 declaration wording verbatim, apart from the explicitly
# permitted reproduction-file-list update in Data and code availability.  The
# separate registers retain the authors' unconfirmed status; no new factual
# claim or approval is added here.
decls = r"""\section*{Declarations}

\noindent\textbf{Funding:} This research did not receive any specific grant from funding agencies in the public, commercial, or not-for-profit sectors.

\medskip
\noindent\textbf{Declaration of competing interest:} The authors declare no competing interests.

\medskip
\noindent\textbf{Data and code availability:} The deterministic verification code supporting the finite computations reported in this article is publicly available at\\
\url{https://github.com/arunyadav0307-stack/Skew-Twist}\\
in the files \texttt{verify\_all.py}, \texttt{examples/phaseA/phaseA\_verify.py} and \texttt{reproduce\_all.py} of the accompanying repository snapshot; the verification scripts and audit records are included in the repository.

"""

ai_decl = r"""\section*{Declaration of generative AI and AI-assisted technologies in the manuscript preparation process}

During the preparation of this work the author(s) used an AI assistant accessed through Arena.ai's Agent Mode in order to assist in developing the manuscript text and the presentation of its proofs, in revising the manuscript in response to review, in designing and implementing the computational verification of the explicit finite-field examples reported in this article, and in preparing the accompanying submission material. After using this tool/service, the author(s) reviewed and edited the content as needed and take(s) full responsibility for the content of the published article.

"""

out = preamble + "\n" + intro + "\n" + body.rstrip() + "\n\n" + concl + "\n" + decls + "\n" + ai_decl + "\n" + bib + "\n\\end{document}\n"
# Phase 12 submission guards: keep the confirmed author emails in future
# generated versions.  Citation/reference consistency is checked below.
assert r"\ead{arunyadav0307@gmail.com}" in out
assert r"\ead{vipin@gurugramuniversity.com}" in out
# Typesetting fix: literal Unicode em-dashes are replaced by LaTeX ---.
# The Phase 10 quantum rewrite may change the number of these characters.
out = out.replace('\u2014', '---')
guard_declarations(out)
open(root + '/main_research_paper.tex', 'w').write(out)
print("main_research_paper.tex written:", len(out.splitlines()), "lines")
# quick label/ref inventory
labels = re.findall(r'\\label\{([^}]*)\}', out)
refs = re.findall(r'\\(?:ref|eqref)\{([^}]*)\}', out)
cites = re.findall(r'\\cite\{([^}]*)\}', out)
bibitems = re.findall(r'\\bibitem\{([^}]*)\}', out)
print("labels:", len(labels), "unique:", len(set(labels)))
print("undefined refs:", sorted(set(refs) - set(labels)))
cited = set()
for c in cites: cited.update(x.strip() for x in c.split(','))
print("cite keys not in bib:", sorted(cited - set(bibitems)))
print("bib items never cited:", sorted(set(bibitems) - cited))
