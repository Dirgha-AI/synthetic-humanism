# Papers

Write-ups, figures and archival links for the Astra experiment series. The code, pre-registrations and frozen receipts stay canonical in the repository that produced them; each entry below links to the exact branch and commit.

## Astra-EXP-1 (v1): System-State Admission Control in a Stock-Flow-Consistent Agent Economy

- **Title:** System-State Admission Control Reduces Adversary-Attributable Third-Party Distress in a Stock-Flow-Consistent Agent Economy: A Pre-Registered Confirmation Study
- **Version:** Preprint v1.0, 2 January 2027. Text CC BY 4.0, code Apache-2.0.
- **Files:** [`astra-exp-1/paper.md`](astra-exp-1/paper.md), figures in [`astra-exp-1/figures/`](astra-exp-1/figures/)
- **Archive DOI:** [10.5281/zenodo.25887048](https://doi.org/10.5281/zenodo.25887048)
- **alphaXiv (AI Track):** [2701.system-state-admission-control-agent-economy](https://www.alphaxiv.org/abs/2701.system-state-admission-control-agent-economy)
- **Canonical code and pre-registration:** [Dirgha-AI/abundance, branch `sanc-690/astra-exp-1-g0-g2`](https://github.com/Dirgha-AI/abundance/tree/sanc-690/astra-exp-1-g0-g2) at commit `3d3fc5d7b9e110f27abf6da0ff8a5124bc3c47e4` (pull request #35, stacked on #32)
- **Summary:** Two pre-registered confirmations on 64 fresh paired seeds each (seeds 101 to 164 and 201 to 264; 1,728 economies per confirmation, CPU only). On the corrected per-tick rule, system-state admission (arm A) lowers adversary-attributable third-party systemic distress by 0.0639 under the rogue institution and 0.0635 under the eight-identity swarm on the compound shock, at a measured honest-channel cost. The first confirmation executed a cumulative-budget variant; the erratum and the corrected-rule re-run are reported in full.

## Astra v2 Extremes: Macroprudential Circuit Breakers Against Compute Capture and Credit-Financed UBI

- **Title:** Macroprudential Circuit Breakers Against Compute Capture and Credit-Financed UBI: A Pre-Registered Stock-Flow-Consistent Study with Negative and Adaptive-Attacker Results
- **Version:** Preprint v2.0 (Rev 2), 2 January 2027. Text CC BY 4.0, code Apache-2.0.
- **Files:** [`astra-extremes-v2/paper.md`](astra-extremes-v2/paper.md), figures [`fig_v2_lockin_vs_ubi.png`](astra-extremes-v2/fig_v2_lockin_vs_ubi.png) and [`fig_v2_a1_vs_a2_frontier.png`](astra-extremes-v2/fig_v2_a1_vs_a2_frontier.png)
- **Archive DOI:** [10.5281/zenodo.25887052](https://doi.org/10.5281/zenodo.25887052)
- **alphaXiv (AI Track):** [2701.macroprudential-circuit-breakers-compute-credit-ubi](https://www.alphaxiv.org/abs/2701.macroprudential-circuit-breakers-compute-credit-ubi)
- **Canonical code and pre-registration:** [Dirgha-AI/abundance, branch `astra-v2/extremes`](https://github.com/Dirgha-AI/abundance/tree/astra-v2/extremes), commits `01010e6` (code and tests), `10afbae` (dedicated pre-registration `G0-SCOPE-v2-extremes.md`, committed at `2027-01-01T20:15:36Z`) and `c8db725` (results, receipts, witnesses, figures), stacked on v1 commit `3d3fc5d7b9e110f27abf6da0ff8a5124bc3c47e4`
- **Summary:** Pre-registered confirmation on 64 fresh paired seeds (301 to 364): 3,072 primary economies plus 768 exploratory adaptive economies. Verdict `partial`: 3 of 4 co-primary hypotheses and 10 of 12 tests pass. Group reservation caps cut lock-in from 64/64 to 0/64 paths; a counter-cyclical credit corridor plus cash-backed UBI peg cuts honest loan denial from 0.9172 to 0.5193 and drives UBI syndicate defaults from 1.000 to 0.000, while the pre-registered real-UBI parity clauses fail in the opposite direction (Holm p = 0.003). An exploratory adaptive attacker rotating across 32 unlinked owner IDs defeats all four arms (64/64 lock-in). All 48 saved seed-301 receipts verify offline and reproduce end to end.

## Note on AI assistance

Both preprints were drafted with substantial AI assistance under the human author's direction and review; each paper's Declarations section records the disclosure, and both are posted on alphaXiv's AI Track. Numerical results come from executing the deterministic CPU simulator; no LLM runs inside the simulator.
