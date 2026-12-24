# AI-Policy Compliance Status — Generative AI Declaration

Date: 2026-12-24 (UTC). Prepared per Phase 6.1, item 3. This document **does not conceal AI use and does not declare non-use**.

## 1. The author's decision (recorded, applied as instructed)

The author has **explicitly declined** to include a generative-AI declaration in the manuscript at this stage. Per instruction, the declaration has **not** been inserted into `main_research_paper.tex`, and no such statement has been added to the manuscript.

## 2. Actual use of AI in this project (factual, documented)

Generative AI assistance was used substantially in the preparation of this manuscript and its accompanying material. The project record documents this across Phases 0–6: an AI research assistant (Arena.ai Agent Mode) developed the manuscript text and the presentation of its proofs, designed and implemented the computational verification of the finite-field examples, audited and corrected the manuscript in response to supervisor reviews, and prepared the submission documents. This is exactly "use of generative AI tools in the manuscript preparation process" in the sense of the journal's policy.

## 3. The official journal policy (verified against the official source)

Source: Guide for Authors, *Finite Fields and Their Applications*, Elsevier — https://www.sciencedirect.com/journal/finite-fields-and-their-applications/publish/guide-for-authors (read in full, accessed 2026-12-24; Elsevier's GenAI policies for journals are linked from that page). The official text states, verbatim in substance:

- "Authors must declare the use of generative AI tools in the manuscript preparation process upon submission of the paper."
- "The use of AI tools in the manuscript preparation process must be declared by adding a statement at the end of the manuscript when the paper is first submitted. The statement will appear in the published work and should be placed in a new section before the reference list." (An official template for the statement is provided.)
- "If AI tools have been used a disclosure statement is required upon submission."
- "If you have nothing to disclose, you do not need to add a statement." — this exception applies only where **no** AI tools were used; it does not apply here.
- Authors are accountable for ensuring "the use of any tools or sources, AI based or otherwise, is made clear and transparent to readers"; AI tools must not be listed as authors.

## 4. Compliance assessment (the report required by the commission)

- **Would omission violate a mandatory policy?** **YES.** The declaration is mandatory whenever generative AI tools were used in the manuscript preparation process. They were used, substantially and demonstrably. Submitting this manuscript without the statement would violate the journal's mandatory Guide-for-Authors requirement, and — given the extent of the assistance — would also conflict with the authors' stated accountability for transparency.
- **Must submission be blocked until this is resolved?** **YES.** The manuscript cannot be submitted in its current state without either (i) adding the declaration, or (ii) a change in the facts. Since I am instructed not to insert the declaration without authorization, and instructed not to conceal AI use or falsely declare non-use, the only compliant position available is to **block submission and report**. The final classification of this phase is therefore **BLOCKED — MANDATORY REQUIREMENT UNRESOLVED**.
- **What is *not* true:** the manuscript does not falsely declare that no AI was used (it contains no AI statement at all); the cover letter draft does not claim the declaration is present; nothing in this package represents the submission as compliant.

## 5. Resolution paths (author decision required)

1. **Authorize the declaration (recommended, and required by the journal).** The ready-to-paste text — the official template with placeholders for the tool name and reason — is in `AUTHOR_INFORMATION_AND_DECLARATIONS.md` §2.4 (Phase 6, updated in 6.1). On authorization, the section is inserted before the references via `build/assemble.py` and the PDF recompiled (a non-mathematical formatting change; nothing in the proofs changes).
2. **Decline permanently.** Then the manuscript does not meet the journal's mandatory submission requirements. The submission cannot proceed in good faith, and I cannot assist in submitting it while representing it as compliant. The appropriate course would be to raise the question with the editorial office of *Finite Fields and Their Applications* in writing before any submission.
3. Any intermediate wording (e.g., shorter or differently phrased disclosure) is the author's choice, provided it is truthful and placed as a new section before the reference list at first submission.

Until one of these is chosen, **submission is blocked**.
