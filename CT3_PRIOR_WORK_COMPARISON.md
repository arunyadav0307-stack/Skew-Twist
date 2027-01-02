# CT3_PRIOR_WORK_COMPARISON

**Literature/novelty gate for the Phase 2B quantum layer (Task 6).** Date 2026-12-22. The Phase 0/0B access asterisk stands unchanged: **4 paywalled items are PARTIALLY audited (abstracts/fragments only) and MathSciNet is NOT accessible**; no novelty label below is upgraded beyond what full-text checking supports. Items marked PARTIAL may not be cited for content beyond their audited fragments. `LITERATURE_AUDIT.md` and `VERIFIED_REFERENCES.bib` remain the pinning records; nothing was retracted or added to them (no new full texts were obtained this phase).

## 1. Required comparison bodies vs the two candidates

### (a) Mixed-alphabet hull-to-EAQECC
* Li–Hou–Gao–Ma–Mi, CAM 44 art. 423 (paywalled; PARTIAL): hull/LCD criteria for mixed-alphabet (ℤ₂-type) codes with quantum applications, per abstract. **Comparison:** our candidates use the v² = 0 dual-number coupling with κ-Galois forms and the Ω/orthogonal-sum scalarization; whether their conversion matches ours cannot be settled without the full text. **Classification of Candidate A/B: routine application of a standard EA/hull conversion in a setting whose hypotheses we prove ourselves (EA-1/EA-2); NOT claimed as a new construction theorem.**
* Khan–Hossain–Islam (s40314-026-03832-z) and Prakash–Patel–Islam (s40314-025-03349-x) (PARTIAL, abstracts only): hulls/LCD over alphabets like 𝔽₄ + v𝔽₄ (characteristic-2 phenomena overlap with our CT2-C4). **Comparison:** restricted to abstract-level; no upgrade.

### (b) QT / Galois quantum constructions
* Taki Eldin–Solé, FFA 109:102712 (PARTIAL): κ-Galois hulls of metric-linear (MT) codes over fields with GPM machinery, quantum applications per abstract. **Comparison:** field alphabets; no mixed-alphabet coupling form; our EA-1/EA-2 sit in a different (non-field-alphabet) setting. Whether a κ ≠ 0 Hermitian EA variant of our construction exists there is unresolvable without full text — hence our explicit κ = 0 scope.
* Shao–Gao–Mi–Shao QIP 25(1):14 (2026) (PARTIAL): quantum codes from linear codes over finite fields/chain rings per abstract.

### (c) Additive cyclic / constacyclic quantum constructions
* Gao–Wu–Fu FFA 88:102189 (2023) (PARTIAL): hulls of additive cyclic codes; quantum applications per abstract.
* Abdukhalikov–Verma arXiv:2603.06309 (PARTIAL): additive constacyclic/quantum codes.
* Takieldin–Solé (the sole zbMATH hit) (PARTIAL).
**Comparison:** all field/ring-alphabet additive settings without the F × F[v]/⟨v²⟩ coupling form; our Candidate A's exact parameters ((6, 5, 2; 1))₉ are not matched or claimed matched to any of these.

### (d) Non-separable double-cyclic hull / quantum results
* Shukla et al. arXiv:2611.13481 (FULL TEXT audited): Euclidean hulls of non-separable double-cyclic ℤ₂-type codes; Thm 2.3/2.5/3.3/3.6, Cor 2.4/3.7; degree/gcd criteria; hull generator normal forms (B|0),(L|A). **Comparison:** Euclidean, double block length, ℤ₂-type alphabet, degree formulas — orthogonal axis to our Gram-radical dimension formula (T3b) over the v² = 0 alphabet with one twist λ. **Their results do not contain EAQECC constructions in the audited text.** Our CT3 layer is not a generalization of their normal-form theorems (no such claim).
* Shukla et al. AMC 20 (2026) 209–238 (open HTML, audited): related hull/LCD criteria; no mixed-alphabet EAQECC construction found in the audited content.
* Shukla et al. Discrete Math 349:115215 [BIB-only]; Gao–Wu–Fu etc. as above.

## 2. Classification of every Phase 2B result (the honest labels)

| Result | Classification | Basis |
|---|---|---|
| Candidate A: ((6, 5, 2; 1))₉ EA code from g = (1,1\|1,1\|1,1) | **Routine application** (standard EA/hull-to-EAQECC conversion with hypotheses proved) | Conversion mechanism is standard stabilizer/EA; our contribution is hypothesis verification in the mixed-alphabet setting |
| Candidate B: pure-v CSS family, ((6, 4, 0; 1))₉ etc. + d_Q = 1 | **Application + certified negative result** | The CSS conversion is routine; the universal d_Q = 1 trap for pure-v codes is a proved statement (EA-3(B)) not found in the audited literature |
| Ω/orthogonal-sum scalarization + nondegeneracy proof + A-hull ⊊ rad_Ω separation (W2) | **New to this line of inquiry, subject to the PARTIAL asterisk** — internally: new technical content of this project; externally: not located in the audited statements of (a)–(d); full-text comparison with the 4 paywalled items unresolved | Adversarial test + proofs (EA-0/EA-4) |
| Entanglement-from-Ω-Gram derivation (EA-1) with convention pinning | **Standard counting made explicit** (extension/application-class) | Standard symplectic Gram–Schmidt; the convention note is documentation |
| Distance trap (d(C) ≠ d_Q, u-block invisibility) | **Certified negative result** (see Candidate B) | EA-3(B) |
| CT1 amendment (regimes, T2b/T2c/T0c repair) | **New theorem content for this alphabet** where proved (T3b regime-independence, n = 1 / 1-generator dichotomy), **conjecture** where labeled (R-T0c) | `CT1_AMENDMENT_PROOF.md` |

**No result is labeled "new construction theorem". No novelty upgrade is made for any PARTIAL item. MathSciNet remains inaccessible; the 4 paywalled papers remain PARTIALLY audited.**

## 3. What would change the labels

* Full text of Li–Hou–Gao–Ma–Mi (CAM 44:423) or Gao–Wu–Fu (FFA 88:102189) showing an identical EA/hull conversion over v² = 0 alphabets would downgrade "new technical content" to "known result, independently re-derived".
* A published κ ≠ 0 Hermitian EA construction for these forms would make our κ = 0 scope a specialization.
* Until then, both candidates stay **applications**, and the framework results stay **internal new content with an external asterisk**.
