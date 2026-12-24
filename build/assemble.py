import re, sys

root = '/home/user/Skew-Twist'
core = open(root + '/manuscript_core_sections_2-4.tex').read()

# extract the core body: from the first \section{Algebraic setting...} up to (excluding) \begin{thebibliography}
i = core.index('\\section{Algebraic setting and definitions}')
j = core.index('\\begin{thebibliography}')
body = core[i:j]

# ---- surgical citation / cross-reference fixes (assert count == 1 each) ----
edits = [
    # E1: EAQECC notation follows both BDH papers
    ("following\n\\cite{BDH,WildeBrun}.",
     "following\n\\cite{BDH2006,BDH2014,WildeBrun}."),
    # E2: ebit-repair step citation
    ("EAQECC construction~\\cite{BDH,WildeBrun,GalindoHernandoMatsumotoRuano};",
     "EAQECC construction~\\cite{BDH2006,BDH2014,WildeBrun,GalindoHernandoMatsumotoRuano};"),
    # E3: Remark 4.4 standardness citation + hull-entanglement sentence
    ("The conversion itself is standard~\\cite{BDH,WildeBrun,GalindoHernandoMatsumotoRuano}",
     "The conversion itself is standard~\\cite{BDH2006,BDH2014,WildeBrun,GalindoHernandoMatsumotoRuano}"),
    ("$\\Omega$-Gram.  The rank--nullity and bookkeeping steps are routine.",
     "$\\Omega$-Gram; the relation between the hull of the classical code and the\nrequired entanglement goes back to~\\cite{GuendaJitmanGulliver}.  The\nrank--nullity and bookkeeping steps are routine."),
    # E4: Remark 4.4 BDH bound attribution + e-print citations
    ("the Brun--Devetak--Hsieh bound\n$K+2(d_{Q}-1)\\le N+c$~\\cite{BDH}, which is established in the regime\n$d_{Q}\\le(N+2)/2$ (see the regime statements in~\\cite{LA} and the\ne-print statements collected in~\\cite{2105}, and the\nhigh-distance discussion and corrected form in~\\cite{GHW}); below we use\nit only in that regime.",
     "the Brun--Devetak--Hsieh bound\n$K+2(d_{Q}-1)\\le N+c$~\\cite{BDH2006,BDH2014}, which is established in the\nregime $d_{Q}\\le(N+2)/2$ (see the regime statements in~\\cite{LA}, the\ne-print statements in~\\cite{Sok2021} and~\\cite{ChristensenEtAl}, and the\nhigh-distance discussion and corrected form in~\\cite{GHW}); below we use\nit only in that regime."),
    # E5: Remark 2.9 closest prior works added
    ("Galois LCD\ncodes over mixed alphabets have been studied by Bajalan, Fotue Tabue,\nKabor\\'e and Mart\\'inez-Moro~\\cite{Bajalan} and by Jose and\nSharma~\\cite{JoseSharma}, and hulls of double cyclic codes over\n$\\mathbb{Z}_{2}\\times\\mathbb{Z}_{2}$ by Gao, Wu and Fu~\\cite{GaoWuFu};\nthose alphabets and duality pairings are different from the non-reduced",
     "Galois LCD\ncodes over mixed alphabets have been studied by Bajalan, Fotue Tabue,\nKabor\\'e and Mart\\'inez-Moro~\\cite{Bajalan} and by Jose and\nSharma~\\cite{JoseSharma}, and hulls of double cyclic codes over\n$\\mathbb{Z}_{2}\\times\\mathbb{Z}_{2}$ by Gao, Wu and Fu~\\cite{GaoWuFu};\nhulls of non-separable constacyclic codes over an idempotent-generator\nmixed ring and their quantum-code constructions are treated\nin~\\cite{ZhengKongZhang,ZhangKongZheng2026}, hulls of\n$\\mathbb{Z}_{p}\\mathbb{Z}_{p}[v]$-cyclic codes and the associated EAQECC\nconstructions in~\\cite{ShuklaAMC2026}, and hulls of double cyclic codes of\narbitrary block length in~\\cite{ShuklaArXiv2026}; those alphabets and\nduality pairings are different from the non-reduced"),
    # E6: fix dangling cross-reference to the removed draft note
    ("New in this\npaper, subject to the literature-access note at the end of this draft:",
     "New in this\npaper, subject to the literature-access qualification stated in\nSection~\\ref{sec:intro}:"),
]
for old, new in edits:
    n = body.count(old)
    assert n == 1, "edit not unique (%d): %r" % (n, old[:60])
    body = body.replace(old, new)

# sanity: no dangling references to draft apparatus
for bad in ["this draft", "Draft status", "Phase 3", "2105"]:
    assert bad not in body or bad == "verify\\_all.py", "leftover %r" % bad
assert "this draft" not in body
assert "\\cite{2105}" not in body
assert "\\cite{BDH}" not in body and "\\cite{BDH," not in body
assert "verify\\_all.py" in body

preamble = r"""\documentclass[preprint,12pt]{elsarticle}

\usepackage[T1]{fontenc}
\usepackage{amsmath,amssymb,amsthm}
\usepackage[hidelinks]{hyperref}

\journal{Finite Fields and Their Applications}
\biboptions{numbers,sort&compress}

\hypersetup{
  pdftitle={Galois duality and hull structure for non-separable lambda-quasi-twisted codes over a mixed alphabet, with an application to entanglement-assisted quantum codes},
  pdfauthor={Arun Kumar Yadav; Pooja Soni; Vipin Gupta; Manju Pruthi},
  pdfsubject={Coding theory}
}
\urlstyle{same}
\setlength{\emergencystretch}{1em}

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
\title{Galois duality and hull structure for
\texorpdfstring{$\lambda$}{lambda}-quasi-twisted codes over a mixed
alphabet, with an application to entanglement-assisted quantum codes}

\author[inst1]{Arun Kumar Yadav\corref{cor1}}
\ead{arunyadav0307@gmail.com}
\cortext[cor1]{Corresponding author}
\author[inst2]{Pooja Soni}
\author[inst3]{Vipin Gupta}
\author[inst4]{Manju Pruthi}

\affiliation[inst1]{organization={School of Basic and Applied Sciences, K.R. Mangalam University},
            city={Gurugram},
            state={Haryana},
            country={India}}
\affiliation[inst2]{organization={Department of Mathematics, Lovely Professional University},
            state={Punjab},
            country={India}}
\affiliation[inst3]{organization={Department of Mathematics, Gurugram University},
            city={Gurugram},
            state={Haryana},
            country={India}}
\affiliation[inst4]{organization={Department of Mathematics, Indira Gandhi University},
            addressline={Meerpur},
            city={Rewari},
            state={Haryana},
            country={India}}

\begin{abstract}
This paper develops the $\kappa$-Galois duality and hull theory of
$\lambda$-quasi-twisted ($\lambda$-QT) codes over the non-reduced mixed
alphabet $\FA=\F\times(\F+v\F)$, $v^{2}=0$, a finite non-chain
$\F$-algebra whose dual-number component makes the usual field-style duality
transport fail. For an $\F$-linear code $C$ we show that the $\FA$-valued
$\kappa$-Galois pairing vanishes exactly when three scalar forms vanish: the
two coordinate pairings and a coupling form $\varphi_{3}$ that is present
because $v^{2}=0$, while the $\langle x^{3},y^{3}\rangle_{\sigma}$ term is
absent. Consequently the naive transport of the dual to the profile space is
false already at $n=1$, and the correct intertwinement is between the hull
and the radical. The hull is $\F$-linear and totally $\kappa$-isotropic, the
dual has dimension $3n-k$, and $\dim_{\F}h_{\kappa}(C)=k-\rank_{\F}\Gamma$
for a coupling-inclusive Gram matrix $\Gamma$ in every regime, with explicit
generators. In the irreducible regime $x^{n}-\lambda$ the dual is a
coordinate subspace determined by three projection bits of $C$ alone, the
hull satisfies the dichotomy $h_{\kappa}(C)\in\{0,V\}$ with
$h_{\kappa}(C)=V$ exactly for the separable codes $C=A_{0}\times V$, and
explicit codes over $\F_{9}$ show that this boundary is sharp. For
$\kappa=0$ the standard entanglement-assisted stabilizer construction applied
to the profile image $E=\Phi(C)$ yields an EAQECC $[[3n,K,d_{Q};c]]_{q}$ whose
parameters are computed from the coupling-inclusive $\Omega$-Gram matrix,
with $c=\rank_{\F}\Gamma_{\Omega}$; the classical hull lies inside the
$\Omega$-radical and the inclusion can be strict. Two explicit codes over
$\F_{9}$ illustrate the theory: a maximally entangled MDS-EAQECC
$[[6,5,2;1]]_{9}$ saturating the Brun--Devetak--Hsieh bound in its
established regime, and a code with quantum distance one whose classical
distance is two. Every printed numerical value is regenerated by a single
deterministic verification script.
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

out = preamble + "\n" + intro + "\n" + body.rstrip() + "\n\n" + concl + "\n" + bib + "\n\\end{document}\n"
# typesetting fix (recorded in PHASE_4_SUPERVISOR_REPORT.md): the Phase 3 core file
# contains two literal Unicode em-dashes that pdftex rejects; replace with LaTeX ---
assert out.count('\u2014') == 2, out.count('\u2014')
out = out.replace('\u2014', '---')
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
