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
    # E14a (Phase 5.1, 2026-12-24): declare the shorthand phi_i(u,v)=phi_i(Phi u,Phi v)
    # for M-arguments, used in Thm 3.3/3.9, Prop 4.2 etc.; removes a notational abuse.
    ("The form $\\varphi_{3}$ is the \\emph{coupling form}.",
     "The form $\\varphi_{3}$ is the \\emph{coupling form}.  For $u,v\\in M$ we write\n$\\varphi_{i}(u,v)$ as a shorthand for $\\varphi_{i}(\\Phi u,\\Phi v)$ whenever the\narguments are elements of $M$."),
    # E14b (Phase 5.1): the 'vertical stacking has the same rank' sentence in
    # Definition 2.1 is FALSE when sigma^2 != id: on the explicit F-linear code
    # over F_27 (kappa=1, n=2) recorded in PHASE_5_1_SCOPE_CLOSURE.md one has
    # rank Gamma = 2 != 1 = rank Gamma~.  Replaced by the correct statement.
    ("of size $k\\times 3k$ (horizontal concatenation) are attached to the three\nforms on $\\Phi(C)$; the vertical $3k\\times k$ stacking of the same blocks has\nthe same rank, so every dimension statement below is independent of this\nchoice.",
     "of size $k\\times 3k$ (horizontal concatenation) are attached to the three\nforms on $\\Phi(C)$.  The vertical $3k\\times k$ stacking of the same blocks is\n$\\widetilde{\\Gamma}^{\\mathsf T}$ in the notation of Theorem~\\ref{thm:dim}, so\nits rank is $\\rank_{\\F}(\\widetilde{\\Gamma})$; this need not agree with\n$\\rank_{\\F}(\\Gamma)$ when $\\sigma^{2}\\ne\\mathrm{id}$ (an explicit example\nwith $\\rank_{\\F}(\\Gamma)\\ne\\rank_{\\F}(\\widetilde{\\Gamma})$ is recorded in\nthe audit material accompanying this paper), while for\n$\\sigma^{2}=\\mathrm{id}$ the two ranks agree by Theorem~\\ref{thm:dim}.  Every\ndimension statement below is phrased in terms of $\\widetilde{\\Gamma}$, whose\ndefinition is fixed in Theorem~\\ref{thm:dim}, so no choice of stacking\nenters."),
    # E15 (Phase 5.1): Theorem 3.5 -- hypothesis generalized from lambda-QT to
    # F-linear C (the proof never used T_lambda-invariance), and the index
    # placement (Gamma~)_{(i,b),a} corrected to (Gamma~)_{a,(i,b)} matching the
    # declared size k x 3k, so that t^sigma . Gamma~ is a valid row-vector product.
    ("\\begin{theorem}[coupling-inclusive hull dimension and generators]\\label{thm:dim}\nLet $C$ be a $\\lambda$-QT code of dimension $k$ and $\\{b_{a}\\}$ an $\\F$-basis\nof $\\Phi(C)$, with $\\Gamma$ as in \\eqref{eq:Gamma}.  Put\n$\\widetilde{\\Gamma}=(\\Gamma_{1}^{\\mathsf T}\\mid\\Gamma_{2}^{\\mathsf T}\\mid\\Gamma_{3}^{\\mathsf T})$,\nso that $(\\widetilde{\\Gamma})_{(i,b),a}=(\\Gamma_{i})_{ba}$.  Then",
     "\\begin{theorem}[coupling-inclusive hull dimension and generators]\\label{thm:dim}\nLet $C\\subseteq M$ be $\\F$-linear of dimension $k$ (in particular, $C$ may be\nany $\\lambda$-QT code) and $\\{b_{a}\\}$ an $\\F$-basis\nof $\\Phi(C)$, with $\\Gamma$ as in \\eqref{eq:Gamma}.  Put\n$\\widetilde{\\Gamma}=(\\Gamma_{1}^{\\mathsf T}\\mid\\Gamma_{2}^{\\mathsf T}\\mid\\Gamma_{3}^{\\mathsf T})$,\nso that $(\\widetilde{\\Gamma})_{a,(i,b)}=(\\Gamma_{i})_{ba}$.  Then"),
    # E15b (Phase 5.1): with the generalized hypothesis, 'no invariance' is added
    # to the closing sentence of Theorem 3.5.
    ("Both statements hold in Regimes A, B and C alike, with no freeness or\ncoprimality hypothesis.",
     "Both statements hold in Regimes A, B and C alike, with no invariance,\nfreeness or coprimality hypothesis."),
    # E16 (Phase 5.1): Theorem 3.5 proof expanded to full explicitness: the
    # reduction to basis pairs (via Phi F-linearity and left-slot linearity),
    # the semilinear-bijection dimension argument, and the basis-independence
    # sentence are each written out.  The argument is unchanged and complete.
    ("\\begin{proof}\nWrite $z=\\sum_{a}t_{a}b_{a}=Bt^{\\mathsf T}$ with the row vector\n$t=(t_{a})\\in\\F^{1\\times k}$; since $\\{b_{a}\\}$ is a basis of $\\Phi(C)$,\n$z$ ranges over $\\Phi(C)$ bijectively with $t$.  By\nLemma~\\ref{lem:expansion} and right-slot $\\sigma$-semilinearity,\n$z\\in\\Phi(h_{\\kappa}(C))$ if and only if\n$\\varphi_{i}(b_{b},z)=\\sum_{a}t_{a}^{\\sigma}\\varphi_{i}(b_{b},b_{a})\n=\\sum_{a}t_{a}^{\\sigma}(\\Gamma_{i})_{ba}=0$ for all $i$ and $b$, if and only if\n$t^{\\sigma}\\cdot\\widetilde{\\Gamma}=0$; this proves (b).  Moreover\n$t\\mapsto t^{\\sigma}$ is a bijection of $\\F^{1\\times k}$, so the solution set\nof $t^{\\sigma}\\cdot\\widetilde{\\Gamma}=0$ has $\\F$-dimension\n$k-\\rank_{\\F}(\\widetilde{\\Gamma})$ (rank--nullity); since\n$t\\mapsto\\sum_{a}t_{a}b_{a}$ is an $\\F$-linear bijection onto $\\Phi(C)$,\n$\\dim_{\\F}h_{\\kappa}(C)=k-\\rank_{\\F}(\\widetilde{\\Gamma})$, which proves (a).\nBasis-independence holds because $h_{\\kappa}(C)$ is defined without a basis,\nand both sides of (a) are then equal.\n\\end{proof}",
     "\\begin{proof}\nWrite $z=\\sum_{a}t_{a}b_{a}=Bt^{\\mathsf T}$ with the row vector\n$t=(t_{a})\\in\\F^{1\\times k}$; since $\\{b_{a}\\}$ is a basis of $\\Phi(C)$,\n$z$ ranges over $\\Phi(C)$ bijectively with $t$.  Since $\\Phi$ is an\n$\\F$-linear bijection, $\\Phi(h_{\\kappa}(C))=\\Phi(C)\\cap\\Phi(C^{\\perp_{\\kappa}})$,\nand for $z\\in\\Phi(C)$ membership $\\Phi^{-1}(z)\\in C^{\\perp_{\\kappa}}$ holds if\nand only if $\\langle c,\\Phi^{-1}(z)\\rangle_{\\kappa}=0$ for all $c\\in C$, which\nby Lemma~\\ref{lem:expansion} (with the shorthand of Section~\\ref{sec:setting})\nholds if and only if $\\varphi_{i}(\\Phi c,z)=0$ for all $c\\in C$ and all $i$;\nsince $\\{\\Phi c:c\\in C\\}=\\Phi(C)=\\operatorname{span}_{\\F}\\{b_{a}\\}$ and each\n$\\varphi_{i}$ is additive and $\\F$-linear in the left slot, this is equivalent\nto $\\varphi_{i}(b_{b},z)=0$ for all $b$ and $i$.  By additivity and right-slot\n$\\sigma$-semilinearity,\n$\\varphi_{i}(b_{b},z)=\\sum_{a}t_{a}^{\\sigma}\\varphi_{i}(b_{b},b_{a})\n=\\sum_{a}t_{a}^{\\sigma}(\\Gamma_{i})_{ba}=0$ for all $i$ and $b$, if and only if\n$t^{\\sigma}\\cdot\\widetilde{\\Gamma}=0$, because\n$(t^{\\sigma}\\cdot\\widetilde{\\Gamma})_{(i,b)}=\\sum_{a}t_{a}^{\\sigma}(\\Gamma_{i})_{ba}$;\nthis proves (b).  For (a), $t\\mapsto t^{\\sigma}$ is a bijection of\n$\\F^{1\\times k}$ with inverse $s\\mapsto s^{\\sigma^{-1}}$, so the solution set\n$S=\\{t:t^{\\sigma}\\cdot\\widetilde{\\Gamma}=0\\}$ is an $\\F$-subspace, and\n$t\\mapsto t^{\\sigma}$ maps $S$ onto the right kernel\n$\\{s:s\\cdot\\widetilde{\\Gamma}=0\\}$ of the $\\F$-linear map\n$s\\mapsto s\\cdot\\widetilde{\\Gamma}$ on $\\F^{1\\times 3k}$; if\n$s^{1},\\dots,s^{d}$ is an $\\F$-basis of that kernel, then\n$t^{j}=(s^{j})^{\\sigma^{-1}}$ ($1\\le j\\le d$) is an $\\F$-basis of $S$,\nsince $t^{\\sigma}\\in\\operatorname{span}_{\\F}\\{s^{j}\\}$ if and only if\n$t\\in\\operatorname{span}_{\\F}\\{t^{j}\\}$ and $\\F$-independence is preserved by\n$t\\mapsto t^{\\sigma}$.  Rank--nullity gives\n$\\dim_{\\F}S=k-\\rank_{\\F}(\\widetilde{\\Gamma})$; since\n$t\\mapsto\\sum_{a}t_{a}b_{a}$ is an $\\F$-linear bijection onto $\\Phi(C)$,\n$\\Phi(h_{\\kappa}(C))$ is the image of $S$ and\n$\\dim_{\\F}h_{\\kappa}(C)=\\dim_{\\F}\\Phi(h_{\\kappa}(C))=k-\\rank_{\\F}(\\widetilde{\\Gamma})$,\nwhich proves (a).  Finally, (a) has been proved for an arbitrary basis\n$\\{b_{a}\\}$ of $\\Phi(C)$, and its left-hand side $\\dim_{\\F}h_{\\kappa}(C)$ is\ndefined without a basis; hence the right-hand side, and in particular\n$\\rank_{\\F}(\\widetilde{\\Gamma})$, is independent of the chosen basis.\n\\end{proof}"),
    # E17 (Phase 5.1): rem:dim-status named 'the correct coupling-inclusive Gamma'
    # but the theorem's formula uses Gamma~; wording aligned with the statement.
    ("The content\nof Theorem~\\ref{thm:dim} is the correct coupling-inclusive $\\Gamma$\n\\eqref{eq:Gamma} over the mixed non-reduced alphabet \\eqref{eq:alphabet} and\nthe validity in all three regimes, including the non-semisimple one.",
     "The content\nof Theorem~\\ref{thm:dim} is the correct coupling-inclusive Gram data over the\nmixed non-reduced alphabet \\eqref{eq:alphabet} --- the transposed stacking\n$\\widetilde{\\Gamma}$ built from \\eqref{eq:Gamma} --- together with the\nvalidity in all three regimes, including the non-semisimple one, and the\nabsence of any invariance, freeness or coprimality hypothesis."),
    # E18a (Phase 5.1): Proposition 3.12(a) -- LCD criterion spelled out with the
    # explicit matrix, the right-slot forms, and the right-slot hull definition.
    ("\\item[\\textup{(a)}] $C$ is $\\kappa$-Galois LCD if and only if\n$\\rank_{\\F}(\\widetilde{\\Gamma})=k$ (with $\\widetilde{\\Gamma}$ as in\nTheorem~\\ref{thm:dim}; when $\\sigma^{2}=\\mathrm{id}$ this reads\n$\\rank_{\\F}(\\Gamma)=k$);",
     "\\item[\\textup{(a)}] $C$ is $\\kappa$-Galois LCD if and only if\n$\\rank_{\\F}(\\widetilde{\\Gamma})=k$ (here $\\widetilde{\\Gamma}\n=(\\Gamma_{1}^{\\mathsf T}\\mid\\Gamma_{2}^{\\mathsf T}\\mid\\Gamma_{3}^{\\mathsf T})$\nis the coupling-inclusive Gram matrix of Theorem~\\ref{thm:dim}, formed from\nthe right-slot forms \\eqref{eq:forms}, and the hull is the right-slot hull of\nDefinition~\\ref{def:pairing}; when $\\sigma^{2}=\\mathrm{id}$ this reads\n$\\rank_{\\F}(\\Gamma)=k$);"),
    # E18b (Phase 5.1): Proposition 3.12(b),(c) -- note that Gamma=0 and Gamma~=0
    # are equivalent, so the notation cannot be misread.
    ("\\item[\\textup{(b)}] $C\\subseteq C^{\\perp_{\\kappa}}$ if and only if $\\Gamma=0$;\n\\item[\\textup{(c)}] $C=C^{\\perp_{\\kappa}}$ if and only if $\\Gamma=0$ and\n$2k=3n$;",
     "\\item[\\textup{(b)}] $C\\subseteq C^{\\perp_{\\kappa}}$ if and only if $\\Gamma=0$\n(equivalently $\\widetilde{\\Gamma}=0$);\n\\item[\\textup{(c)}] $C=C^{\\perp_{\\kappa}}$ if and only if $\\Gamma=0$\n(equivalently $\\widetilde{\\Gamma}=0$) and $2k=3n$;"),
    # E19 (Phase 5.1): Theorem 3.3 third expression -- phi_i(C,x)=0 clarified to
    # 'phi_i(c,x)=0 for all c in C' (phi_i acts on points, not on sets).
    ("=\\{x\\in C:\\varphi_{i}(C,x)=0,\\ i=1,2,3\\},",
     "=\\{x\\in C:\\varphi_{i}(c,x)=0\\text{ for all }c\\in C,\\ i=1,2,3\\},"),

]
for old, new in edits:
    n = body.count(old)
    assert n == 1, "edit not unique (%d): %r" % (n, old[:60])
    body = body.replace(old, new)

# Phase 9 replaces only the provenance remark as a whole, after the historical
# repairs above.  Theorem statements and proof bodies are not touched.
phase9_start = "\\begin{remark}[provenance: inherited, adapted, new]\\label{rem:provenance}"
phase9_end = "\\end{remark}"
assert body.count(phase9_start) == 1
phase9_i = body.index(phase9_start)
phase9_j = body.index(phase9_end, phase9_i) + len(phase9_end)
phase9_remark = r"""\begin{remark}[provenance and scope]\label{rem:provenance}
The constacyclic and quasi-twisted module framework and the research direction
are inherited from prior work on square-free affine algebras~\cite{YSGP}.
Galois duality over fields is adapted from the multi-twisted code literature
\cite{TakiEldinSole,TakiEldinTwoSided}.  Mixed-alphabet LCD and double-cyclic
hull results provide comparisons~\cite{Bajalan,JoseSharma,GaoWuFu}; constacyclic
hull and quantum constructions over idempotent or other non-chain alphabets are
compared in~\cite{ZhengKongZhang,ZhangKongZheng2026,ShuklaAMC2026,
ShuklaArXiv2026,QianWangWang2026}.
These settings have different ring, module, code-class, or pairing hypotheses
from the coupled alphabet \eqref{eq:alphabet}.  The Euclidean Frobenius-ring
LCD special case~\cite{BhowmickEtAl} does not cover arbitrary non-$R$-closed
$\F$-linear QT subspaces.  The principal structural contribution is the
Regime-A classification in Theorem~\ref{thm:regimeA}, not the alphabet or the
general Gram/rank machinery alone; no exhaustive priority claim is made.
\end{remark}"""
body = body[:phase9_i] + phase9_remark + body[phase9_j:]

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
  pdfauthor={Arun Kumar Yadav and Vipin Gupta},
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
\author[inst2]{Vipin Gupta}
\cortext[cor1]{Corresponding author: Arun Kumar Yadav (arunyadav0307@gmail.com); co-author email: Vipin Gupta (vipin@gurugramuniversity.com)}

\affiliation[inst1]{organization={School of Basic and Applied Sciences, K.R. Mangalam University},
            city={Gurugram},
            country={India}}
\affiliation[inst2]{organization={Department of Mathematics, Gurugram University},
            city={Gurugram},
            country={India}}

\begin{abstract}
We study $\lambda$-quasi-twisted ($\lambda$-QT) codes as $\F$-linear
$T_{\lambda}$-invariant subspaces of
$M=\F^{n}\times D^{n}$ over $\FA=\F\times D$, $D=\F[v]/\langle v^{2}\rangle$.
Here $n\ge1$, $\lambda\in\F^{\times}$, $R=\FA$, and
$S=\F[x]/\langle x^{n}-\lambda\rangle$.  Such codes are $S$-submodules of
$M\cong S^{3}$, but need not be $R$-submodules,
free, or separable.  The $\FA$-valued $\kappa$-Galois pairing expands into two
coordinate forms and a coupling form $\varphi_{3}$, and naive field-style dual
transport to the profile image fails.  For an arbitrary $\F$-linear $C$, we
describe the dual using the $R$-submodule $RC$ generated by $C$, and the hull
by a right radical and a coupling-inclusive Gram matrix.  In Regime A, where
$x^{n}-\lambda$ is irreducible and $S$ is a field, three projection bits
determine a coordinate dual and a two-value hull dichotomy with an explicit
separable biconditional.  Theorem~\ref{thm:regimeA}(c) evaluates $\Phi(RC)$,
gives a projection-bit dimension test for $RC=C$, and lists six $R$-closed
profile forms.
A scoped consequence is equality of the left- and right-slot duals and hulls
in Regime A; no general slot-symmetry or double-dual assertion is made.  For
$\kappa=0$, the standard entanglement-assisted stabilizer construction applied
to $\Phi(C)$ gives an EAQECC whose parameters are computed from the Gram
matrix of $\Omega=\varphi_{1}+\varphi_{2}+\varphi_{3}$, and the classical
hull can lie strictly inside the $\Omega$-radical.  Two explicit $\F_{9}$ examples give the verified tuples
$[[6,5,2;1]]_{9}$ and $[[6,4,1]]_{9}$.
The Regime-A classification is the principal structural contribution; general
Gram and quantum conversion methods are not claimed as new, and no priority,
record, or optimality assertion is made.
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

decls = r"""\section*{Declarations}

\noindent\textbf{Funding:} This research did not receive any specific grant from funding agencies in the public, commercial, or not-for-profit sectors.

\medskip
\noindent\textbf{Declaration of competing interest:} The authors declare no competing interests.

\medskip
\noindent\textbf{Data and code availability:} The verification code that regenerates every printed numerical value reported in this article is publicly available at\\
\url{https://github.com/arunyadav0307-stack/Skew-Twist}\\
at commit\\
\texttt{9f79ae347625d74ebf5f1fdd62eb6a7082bab750}\\
(files \texttt{verify\_all.py}, \texttt{phase51/} and \texttt{phase52/}).

"""

ai_decl = r"""\section*{Declaration of generative AI and AI-assisted technologies in the manuscript preparation process}

During the preparation of this work the author(s) used an AI assistant accessed through Arena.ai's Agent Mode in order to assist in developing the manuscript text and the presentation of its proofs, in revising the manuscript in response to review, in designing and implementing the computational verification of the explicit finite-field examples reported in this article, and in preparing the accompanying submission material. After using this tool/service, the author(s) reviewed and edited the content as needed and take(s) full responsibility for the content of the published article.

"""

out = preamble + "\n" + intro + "\n" + body.rstrip() + "\n\n" + concl + "\n" + decls + "\n" + ai_decl + "\n" + bib + "\n\\end{document}\n"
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
