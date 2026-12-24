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
    # E7 (Phase 5, 2026-12-24): Theorem 3.3, slot-convention repair. The automorphism
    # sigma acts on the right slot of the pairing (Def 2.1), so the hull element
    # occupies the right slot; the left-slot form printed for general kappa is valid
    # only when sigma^2 = id (equivalently m | 2*kappa).  Explicit counterexample for
    # sigma^2 != id over F27 with kappa=1, n=2, dim C=3 (lambda-QT) is recorded in
    # PHASE_5_SUPERVISOR_REVIEW.md.  The repaired right-slot forms hold for every kappa.
    ("=\\{x\\in C:\\varphi_{i}(x,C)=0,\\ i=1,2,3\\},\n\\end{equation}\nwhere $\\operatorname{Rad}\\Phi C\n=\\bigcap_{i=1}^{3}\\{z\\in\\Phi C:\\varphi_{i}(z,\\Phi C)=0\\}$.  Moreover",
     "=\\{x\\in C:\\varphi_{i}(C,x)=0,\\ i=1,2,3\\},\n\\end{equation}\nwhere $\\operatorname{Rad}\\Phi C\n=\\bigcap_{i=1}^{3}\\{z\\in\\Phi C:\\varphi_{i}(\\Phi C,z)=0\\}$ (the right radical of $\\Phi C$; see the slot-convention remark below).  Moreover"),
    # E7b (Phase 5): insert the explanatory remark after the proof of Theorem 3.3
    ("$x,y\\in h_{\\kappa}(C)$ we have $x\\in C$ and $y\\in C^{\\perp_{\\kappa}}$, hence\n$\\langle x,y\\rangle_{\\kappa}=0$ by definition of the dual.\n\\end{proof}",
     "$x,y\\in h_{\\kappa}(C)$ we have $x\\in C$ and $y\\in C^{\\perp_{\\kappa}}$, hence\n$\\langle x,y\\rangle_{\\kappa}=0$ by definition of the dual.\n\\end{proof}\n\n\\medskip\\noindent\\textbf{Remark (slot convention in \\eqref{eq:radical}).}\nIn Definition~\\ref{def:pairing} the automorphism $\\sigma$ acts on the right\nslot, so membership in $C^{\\perp_{\\kappa}}$ is tested as\n$\\langle c,x\\rangle_{\\kappa}=0$ for all $c\\in C$: the hull element occupies\nthe right slot.  Accordingly $\\operatorname{Rad}\\Phi C$ is the right\nradical $\\bigcap_{i}\\{z\\in\\Phi C:\\varphi_{i}(\\Phi C,z)=0\\}$, and the third\nexpression of \\eqref{eq:radical} places the hull element in the right slot.\nIf $\\sigma^{2}=\\mathrm{id}$ -- equivalently $m\\mid 2\\kappa$, in particular\n$\\kappa=0$ -- then $(\\varphi_{i}(u,v))^{\\sigma}=\\varphi_{i}(v,u)$ for all\n$u,v\\in\\F^{3n}$, the two slots may be exchanged, and \\eqref{eq:radical} reads\nin either slot order; this covers $\\kappa=0$, every worked example of this\npaper, and the whole of Section~\\ref{sec:eaqecc}.  For $\\sigma^{2}\\ne\\mathrm{id}$\nthe two slot orders define different sets in general (an explicit example is\nrecorded in the audit material accompanying this paper), and only the\nright-slot forms above are correct."),
    # E7c (Phase 5, 2026-12-24): proof of Theorem 3.3, the slot-swap step itself
    ("if and only if\n$\\Phi y\\in\\bigcap_{i}\\{z:\\varphi_{i}(z,\\Phi C)=0\\}$, the second slot running\nover $\\Phi C$ because $\\Phi$ is a bijection $C\\to\\Phi C$.",
     "if and only if\n$\\Phi y\\in\\bigcap_{i}\\{z:\\varphi_{i}(\\Phi C,z)=0\\}$, the first slot running\nover $\\Phi C$ because $\\Phi$ is a bijection $C\\to\\Phi C$."),
    # E8 (Phase 5, 2026-12-24): Theorem 3.5, slot-convention repair.  Correct general
    # forms use Gtilde = (Gamma_1^T | Gamma_2^T | Gamma_3^T); when sigma^2 = id,
    # Gtilde = Gamma^sigma entrywise, rank Gtilde = rank Gamma, and the printed
    # forms (k - rank Gamma; t.Gamma = 0) are correct.  Counterexample for
    # sigma^2 != id recorded in PHASE_5_SUPERVISOR_REVIEW.md.
    ("\\begin{theorem}[coupling-inclusive hull dimension and generators]\\label{thm:dim}\nLet $C$ be a $\\lambda$-QT code of dimension $k$ and $\\{b_{a}\\}$ an $\\F$-basis\nof $\\Phi(C)$, with $\\Gamma$ as in \\eqref{eq:Gamma}.  Then\n\\begin{enumerate}\n\\item[\\textup{(a)}] $\\dim_{\\F}h_{\\kappa}(C)=k-\\rank_{\\F}(\\Gamma)$; the right\nside is independent of the chosen basis;\n\\item[\\textup{(b)}] $\\Phi(h_{\\kappa}(C))\n=\\bigl\\{\\textstyle\\sum_{a}t_{a}b_{a}:\\ t=(t_{a})\\in\\F^{1\\times k},\\ t\\cdot\\Gamma=0\\bigr\\}$;\nequivalently, if $B$ is the $3n\\times k$ matrix with columns $b_{a}$, then\n$\\Phi(h_{\\kappa}(C))=\\{Bt^{\\mathsf T}:\\ t\\in\\F^{1\\times k},\\ t\\cdot\\Gamma=0\\}$.\n\\end{enumerate}\nBoth statements hold in Regimes A, B and C alike, with no freeness or\ncoprimality hypothesis.\n\\end{theorem}\n\n\\begin{proof}\n(a) The map $L\\colon C\\to\\F^{3k}$, $x\\mapsto(\\varphi_{i}(x,b_{a}))_{i,a}$, is\n$\\F$-linear (left-slot linearity) and\n$\\ker L=h_{\\kappa}(C)$ by Theorem~\\ref{thm:radical}\n($\\varphi_{i}(x,C)=0$ iff $\\varphi_{i}(x,b_{a})=0$ for all $a$).  In the\nbasis $\\{b_{a}\\}$ of $C$ and the standard basis of $\\F^{3k}$ the matrix of\n$L$ is the vertical stacking of the transposed blocks $\\Gamma_{i}^{\\mathsf T}$,\na $3k\\times k$ matrix of rank $\\rank_{\\F}(\\Gamma)$; rank--nullity over $\\F$\ngives $\\dim_{\\F}h_{\\kappa}(C)=k-\\rank_{\\F}(\\Gamma)$.  Basis-independence\nholds because $L$ is defined without a basis; a change of basis replaces\n$\\Gamma$ by $P\\Gamma Q$ with $P,Q$ invertible, preserving rank.\n(b) Writing $z=\\sum_{a}t_{a}b_{a}=Bt^{\\mathsf T}$ with the row vector\n$t=(t_{a})\\in\\F^{1\\times k}$,\nTheorem~\\ref{thm:radical} and left-slot linearity give\n$z\\in\\Phi(h_{\\kappa}(C))$ iff $\\varphi_{i}(z,b_{b})=0$ for all $i,b$ iff\n$\\sum_{a}t_{a}(\\Gamma_{i})_{ab}=0$ for all $i,b$ iff $t\\cdot\\Gamma=0$.\n\\end{proof}",
     "\\begin{theorem}[coupling-inclusive hull dimension and generators]\\label{thm:dim}\nLet $C$ be a $\\lambda$-QT code of dimension $k$ and $\\{b_{a}\\}$ an $\\F$-basis\nof $\\Phi(C)$, with $\\Gamma$ as in \\eqref{eq:Gamma}.  Put\n$\\widetilde{\\Gamma}=(\\Gamma_{1}^{\\mathsf T}\\mid\\Gamma_{2}^{\\mathsf T}\\mid\\Gamma_{3}^{\\mathsf T})$,\nso that $(\\widetilde{\\Gamma})_{(i,b),a}=(\\Gamma_{i})_{ba}$.  Then\n\\begin{enumerate}\n\\item[\\textup{(a)}] $\\dim_{\\F}h_{\\kappa}(C)=k-\\rank_{\\F}(\\widetilde{\\Gamma})$; the right\nside is independent of the chosen basis;\n\\item[\\textup{(b)}] $\\Phi(h_{\\kappa}(C))\n=\\bigl\\{\\textstyle\\sum_{a}t_{a}b_{a}:\\ t=(t_{a})\\in\\F^{1\\times k},\\ t^{\\sigma}\\cdot\\widetilde{\\Gamma}=0\\bigr\\}$;\nequivalently, if $B$ is the $3n\\times k$ matrix with columns $b_{a}$, then\n$\\Phi(h_{\\kappa}(C))=\\{Bt^{\\mathsf T}:\\ t\\in\\F^{1\\times k},\\ t^{\\sigma}\\cdot\\widetilde{\\Gamma}=0\\}$.\n\\end{enumerate}\nBoth statements hold in Regimes A, B and C alike, with no freeness or\ncoprimality hypothesis.  If $\\sigma^{2}=\\mathrm{id}$ then\n$\\widetilde{\\Gamma}=\\Gamma^{\\sigma}$ entrywise, so\n$\\rank_{\\F}(\\widetilde{\\Gamma})=\\rank_{\\F}(\\Gamma)$ and\n$t^{\\sigma}\\cdot\\widetilde{\\Gamma}=0$ is equivalent to $t\\cdot\\Gamma=0$; in\nthat case the statements read $\\dim_{\\F}h_{\\kappa}(C)=k-\\rank_{\\F}(\\Gamma)$ and\n$\\Phi(h_{\\kappa}(C))=\\{\\sum_{a}t_{a}b_{a}:t\\cdot\\Gamma=0\\}$.\n\\end{theorem}\n\n\\begin{proof}\nWrite $z=\\sum_{a}t_{a}b_{a}=Bt^{\\mathsf T}$ with the row vector\n$t=(t_{a})\\in\\F^{1\\times k}$; since $\\{b_{a}\\}$ is a basis of $\\Phi(C)$,\n$z$ ranges over $\\Phi(C)$ bijectively with $t$.  By\nLemma~\\ref{lem:expansion} and right-slot $\\sigma$-semilinearity,\n$z\\in\\Phi(h_{\\kappa}(C))$ if and only if\n$\\varphi_{i}(b_{b},z)=\\sum_{a}t_{a}^{\\sigma}\\varphi_{i}(b_{b},b_{a})\n=\\sum_{a}t_{a}^{\\sigma}(\\Gamma_{i})_{ba}=0$ for all $i$ and $b$, if and only if\n$t^{\\sigma}\\cdot\\widetilde{\\Gamma}=0$; this proves (b).  Moreover\n$t\\mapsto t^{\\sigma}$ is a bijection of $\\F^{1\\times k}$, so the solution set\nof $t^{\\sigma}\\cdot\\widetilde{\\Gamma}=0$ has $\\F$-dimension\n$k-\\rank_{\\F}(\\widetilde{\\Gamma})$ (rank--nullity); since\n$t\\mapsto\\sum_{a}t_{a}b_{a}$ is an $\\F$-linear bijection onto $\\Phi(C)$,\n$\\dim_{\\F}h_{\\kappa}(C)=k-\\rank_{\\F}(\\widetilde{\\Gamma})$, which proves (a).\nBasis-independence holds because $h_{\\kappa}(C)$ is defined without a basis,\nand both sides of (a) are then equal.\n\\end{proof}"),
    # E9 (Phase 5, 2026-12-24): Proposition 3.12(a) inherits the same repair
    ("\\item[\\textup{(a)}] $C$ is $\\kappa$-Galois LCD if and only if\n$\\rank_{\\F}(\\Gamma)=k$;",
     "\\item[\\textup{(a)}] $C$ is $\\kappa$-Galois LCD if and only if\n$\\rank_{\\F}(\\widetilde{\\Gamma})=k$ (with $\\widetilde{\\Gamma}$ as in\nTheorem~\\ref{thm:dim}; when $\\sigma^{2}=\\mathrm{id}$ this reads\n$\\rank_{\\F}(\\Gamma)=k$);"),
    ("(a) $h_{\\kappa}(C)=0$ iff $\\dim_{\\F}h_{\\kappa}(C)=0$ iff $\\rank_{\\F}(\\Gamma)=k$,\nby Theorem~\\ref{thm:dim}(a).",
     "(a) $h_{\\kappa}(C)=0$ iff $\\dim_{\\F}h_{\\kappa}(C)=0$ iff $\\rank_{\\F}(\\widetilde{\\Gamma})=k$,\nby Theorem~\\ref{thm:dim}(a)."),
    # E10 (Phase 5): precise citation in Proposition 3.12(b) (the step uses Lemma 3.1)
    ("iff\n$C\\subseteq C^{\\perp_{\\kappa}}$ by Theorem~\\ref{thm:radical}.",
     "iff\n$C\\subseteq C^{\\perp_{\\kappa}}$ by Lemma~\\ref{lem:expansion}."),
    # E11 (Phase 5): Proposition 4.2 proof, slot order made consistent with repaired Thm 3.3
    ("If $x\\in h_{A}$ then $\\varphi_{i}(x,c)=0$ for all $c\\in C$ and each $i$\n(Theorem~\\ref{thm:radical}),",
     "If $x\\in h_{A}$ then $\\varphi_{i}(c,x)=0$ for all $c\\in C$ and each $i$\n(Theorem~\\ref{thm:radical}),"),
    # E13 (Phase 5, 2026-12-24): Proposition 4.1 proof -- the second substitution as
    # printed ("y^1=y^3=0 gives <x^3,y^2>=0 for all y^2") omits the <x^2,y^2> term;
    # the three substitutions do prove nondegeneracy, but in the order x^1=0, x^2=0,
    # x^3=0.  Reordered below; statement unchanged and true.
    ("$y^{2}=y^{3}=0$ gives $\\langle x^{1},y^{1}\\rangle=0$ for all $y^{1}$, so\n$x^{1}=0$ (nondegeneracy of the standard form on $\\F^{n}$); then\n$y^{1}=y^{3}=0$ gives $\\langle x^{3},y^{2}\\rangle=0$ for all $y^{2}$, so\n$x^{3}=0$; then $y^{1}=y^{2}=0$ gives $\\langle x^{2},y^{3}\\rangle=0$ for all\n$y^{3}$, so $x^{2}=0$.",
     "$y^{2}=y^{3}=0$ gives $\\langle x^{1},y^{1}\\rangle=0$ for all $y^{1}$, so\n$x^{1}=0$ (nondegeneracy of the standard form on $\\F^{n}$); then\n$y^{1}=y^{2}=0$ gives $\\langle x^{2},y^{3}\\rangle=0$ for all $y^{3}$, so\n$x^{2}=0$; then $y^{1}=y^{3}=0$ gives $\\langle x^{3},y^{2}\\rangle=0$ for all\n$y^{2}$ (as $x^{2}=0$), so $x^{3}=0$."),
    # E12 (Phase 5, 2026-12-24): define the F9 numeral convention at first use
    ("\\item[\\textup{(a)}] over $\\F_{9}$ with $n=2$, $\\lambda=3$ (so $x^{2}-3$\nsplits over $\\F_{9}$), $\\kappa=0$, the $\\lambda$-QT code",
     "\\item[\\textup{(a)}] over $\\F_{9}=\\F_{3}[t]/\\langle t^{2}+1\\rangle$, whose\nelements are written $0,\\ldots,8$ via $a+bt\\mapsto a+3b$ (so $t=3$, $2=-1$,\n$1+t=4$, $2t=6$, $1+2t=7$, $2+2t=8$), with $n=2$, $\\lambda=3$ (so\n$x^{2}-3$ splits over $\\F_{9}$), $\\kappa=0$, the $\\lambda$-QT code"),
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
  pdftitle={Galois duality and hull structure for lambda-quasi-twisted codes over a mixed alphabet, with an application to entanglement-assisted quantum codes},
  pdfauthor={[Author list to be supplied and confirmed by the author team]},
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

\author[inst1]{[Author name(s) to be supplied and confirmed by the author team]\corref{cor1}}
\cortext[cor1]{Corresponding author and email to be supplied by the author team}

\affiliation[inst1]{organization={[Affiliation(s) to be supplied and confirmed by the author team]},
            city={[City to be supplied]},
            state={[State to be supplied]},
            country={[Country to be supplied]}}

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
dual has dimension $3n-k$, and $\dim_{\F}h_{\kappa}(C)=k-\rank_{\F}\widetilde{\Gamma}$
for a coupling-inclusive Gram matrix $\widetilde{\Gamma}$ in every regime,
with explicit generators; for $\sigma^{2}=\mathrm{id}$ (in particular
$\kappa=0$) $\widetilde{\Gamma}$ may be replaced by the Gram matrix $\Gamma$. In the irreducible regime $x^{n}-\lambda$ the dual is a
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
