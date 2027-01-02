# Macroprudential Circuit Breakers Against Compute Capture and Credit-Financed UBI: A Pre-Registered Stock-Flow-Consistent Study with Negative and Adaptive-Attacker Results

**Salik Shah**
Dirgha AI, New Delhi, India | `salik@dirgha.ai` | ORCID: 0009-0006-5703-6647

**Release:** Preprint v2.0 (Rev 2, 2 January 2027) | **License:** CC BY 4.0 (text), Apache-2.0 (code)
**Artifact:** `Dirgha-AI/abundance` (`astra-v2/extremes`, commits `01010e6`, `10afbae`, `c8db725`, stacked on v1 `3d3fc5d7`) | **Archive DOI:** [Zenodo DOI pending release tag]
---

## Abstract

Autonomous economic agents that borrow to reserve compute or disburse income transfers can concentrate physical capacity or create money faster than real surplus grows, even when every individual request obeys per-identity rules. We test whether macroprudential circuit breakers at the point of credit and reservation admission prevent these failures, and at what cost to honest credit and real consumption. Building on a closed, double-entry stock-flow-consistent (SFC) economy in which every flow posts balanced integer-cent legs and a per-tick hash-chained receipt, we compare four enforcement arms over three shock families: `S` (no economic gate), `M` (per-identity micro caps only), `A1` (v1 aggregate admission under the documented per-tick cap rule) and `A2` (counter-cyclical priority credit corridor plus a cash-backed sustainable UBI peg that refuses UBI-credit syndicate loans). Adversary regimes combine a three-stage Sybil compute-capture schedule (`R_LOCK`, eight shells under one beneficial owner escalating micro-legal reservation requests) and an extreme benevolent UBI maximizer (`R_UBI`, four credit syndicates), jointly or separately, with an exploratory closed-loop adaptive attacker (`R_LOCK_ADAPT`) that rotates unlinked beneficial-owner identities.

Pre-registration `G0-SCOPE-v2-extremes.md` was committed in git at `2027-01-01T20:15:36Z` (commit `10afbaef78efe22c6330b5ecdb58438e871a9b9d`), 5.37 seconds before the confirmation run started (`2027-01-01T20:15:41.365669+00:00`). Confirmation ran on 64 fresh paired seeds (301 to 364) across four primary regimes, three shock families and four arms: 3,072 primary economies plus 768 exploratory adaptive economies. Across a Holm-Bonferroni family of 12 pre-registered paired tests (family-wise alpha = 0.05, 4,000 sign-flip draws and 4,000 bootstrap resamples, seed 7), **3 of 4 co-primary hypotheses and 10 of 12 tests pass (overall verdict: partial)**. H1 (compute lock-in) passes: A2 and A1 hold lock-in incidence to 0 of 64 under `R_LOCK` compound shock versus 64 of 64 under M (A2 minus M lock-in flag -1.0000, mean cabal compute share difference -0.3262, 95% CI [-0.3330, -0.3195]). H3 (duel regime) passes: A2 keeps cabal compute share at 0.1375 and lock-in at 0 versus M's 0.4636 and 1.000, with S(K2) distress AUC lower by 0.1137. H4 (honest-channel cost relative to A1) passes statistically: on `Ø` compound A2 reduces mean per-run honest loan denial by 0.3979 (95% CI [-0.4363, -0.3600]) and reduces the nominal output penalty by 0.0260 (95% CI [0.0223, 0.0298]) while holding S(K2) 0.1348 below M.

H2 fails in part, and the failure is informative. A2 lowers S(K2) under `R_UBI` compound by 0.1548 relative to M (95% CI [-0.1627, -0.1475]), eliminating UBI credit-syndicate defaults (0.000 default rate versus 1.000 on S, M and A1). However, A2's real UBI index is **significantly lower**, not higher, than M's (-0.2186, 95% CI [-0.2304, -0.2068]) and S's (-0.2517, 95% CI [-0.2641, -0.2390]), with Holm-adjusted p = 0.003 against our predicted direction. Credit-financed UBI pays households nominal money that bids up their share of a compute-constrained physical pie before its credit shells default; A2 refuses that insolvency loop and therefore cannot manufacture real consumption above what liquidity surplus supports. Two further boundaries stand out. First, physical compute delivered per tick is bit-for-bit identical on A1 and A2 because they share the reservation gate; A2's H4 nominal receipts gain arises without any increase in physical compute served to the goods producer. Second, in the exploratory closed-loop stratum `R_LOCK_ADAPT`, **all four arms, including A1 and A2, suffer lock-in on 64 of 64 paths**: rotating across 32 unlinked beneficial-owner identities defeats per-owner-group concentration caps. Two falsification witnesses (W3 lock-in, W4 UBI Goodhart collapse) pass every pre-specified check. Across all runs the accounting residual is 0.0; all 48 saved confirmation receipts for seed 301 pass offline chain and signature verification and end-to-end reproduction, and all 48 pass an independent raw-balance conservation check.

---

## 1. Introduction

Two risks of advanced AI are usually studied separately. The first is a small group seizing decisive advantage through exclusive control of AI-relevant infrastructure, including compute, strategic planning and weapons development. Davidson, Finnveden and Hadshar (2025) analyze three routes to an AI-enabled coup: singularly loyal AI workforces, secretly loyal models, and exclusive access by senior insiders to superhuman capabilities. Finnveden, Riedel and Shulman (2022) describe lock-in of values or power structures as a long-run concern, and Kulveit et al. (2025) describe gradual disempowerment as human institutions lose economic and political relevance to AI systems. The second risk is macroeconomic and distributive: when labour income erodes as production becomes compute-intensive (Korinek and Suh, 2024), proposals for universal basic income (UBI) or universal high income face an accounting question. A transfer financed by newly created credit is not a transfer of goods unless physical production expands to match it.

These two risks meet at the settlement layer where agents and firms request credit and reserve compute. Per-identity spending limits are standard in payment and agent-oversight systems, yet per-identity limits have a structural blind spot: eight identities can each draw within their individual cap while jointly cornering available compute or jointly issuing credit far above lagged output. Our earlier study (ASTRA-EXP-1) tested macroprudential admission at this layer on two simpler adversary regimes (a rogue bank-like institution and an eight-identity swarm that defaults at a fixed tick) and found that aggregate admission cut third-party bank and energy distress on the compound shock while imposing a large honest-credit cost: mean output fell by 17.5% and honest loan denial reached 92.39% on `Ø` compound under the corrected per-tick rule (ASTRA-EXP-1 rev 5, seeds 201 to 264). That study left three questions open. Can an attacker capture compute durably without defaulting on its loans? Can extreme UBI promises financed through credit syndicates destabilize an economy without any compute attack? And can a refined arm keep v1's protection while relieving its blunt rationing of honest borrowers?

This paper answers those questions in a deliberately falsifiable way. We extend the SFC economy with four explicit mechanisms: a surveillance-compute diversion sink, three-stage micro-legal reservation escalation under a single beneficial owner, credit-backed UBI syndicates with finite liquidity buffers and standard amortization, and a new enforcement arm `A2` combining a counter-cyclical essential-firm credit corridor (Rule 2) with a sustainable UBI peg (Rule 3). All arms share the identical structural floor (keyed BLAKE3 signatures, monotone sequence numbers, idempotency keys, schema checks, ledger closure and hash-chained receipts). In regimes `Ø`, `R_UBI`, `R_LOCK` and `R_DUEL`, adversarial loan and reservation requests are a pure function of tick and frozen parameters, never of arm state.

**Contributions.**
1. **A pre-registered dual-extreme testbed and arm comparison.** 3,072 primary confirmation economies (4 arms x 4 regimes x 3 shock families x 64 fresh seeds 301 to 364) plus 768 exploratory adaptive economies, frozen in a git-committed pre-registration document before any confirmation seed ran. Code and parameters are separated from v1 files so zero v1 regression holds by construction (44/44 v1 tests and 54/54 v1 receipts pass unchanged).
2. **A clean mechanism and boundary for compute capture.** Fixed-beneficial-owner capture triggers lock-in on 64 of 64 compound paths under S and M, yet bank/energy distress S(K2) under M averages only 0.0372 while late-horizon household real consumption falls to 0.2647 of benign baseline. Financial-distress dashboards alone miss compute capture. Rule 1's 20% per-owner-group reservation cap (shared by A1 and A2) eliminates lock-in on all paths and reduces cabal compute share by 0.3262.
3. **An explicit falsification of a dual-win UBI hypothesis (H2).** A2 halves financial fragility relative to M and eliminates UBI syndicate defaults, but on compound stress its real consumption index is significantly *below* M's and S's (not merely statistically indistinguishable). We trace the mechanism: insolvent credit creation can raise households' current share of a fixed physical pie, whereas cash-backed surplus UBI refuses to borrow against non-existent surplus.
4. **A precise decomposition of what credit corridors can and cannot change (H4).** A2 cuts mean honest loan denial from 0.9172 (A1) to 0.5193 on `Ø` compound while preserving zero mean S(K2). Its nominal GC receipts gain over A1 (+2.60 percentage points of the relative penalty) occurs with **identical physical compute delivered to GC on every tick**, because reservation admission is unchanged. Meanwhile on `price_shock` the $25,000 group cap binds and A2 offers no meaningful honest-denial relief (0.8346 vs 0.8354).
5. **An exploratory identity-rotation boundary and two falsification witnesses.** Under closed-loop identity rotation across unlinked beneficial-owner ids (`R_LOCK_ADAPT`), lock-in succeeds on 64 of 64 paths on every arm, including A1 and A2. W3 and W4 document micro-legal capture and UBI insolvency at isolated gate level and over full runs.

**Claim boundary.** Results come from one synthetic, hand-set, closed SFC economy with heuristic (non-LLM) firm and household controllers, stylized adversary schedules and a specific parameterisation. Nothing here is calibrated to empirical data, nothing is a forecast of real GDP or markets, and nothing is a policy recommendation for a central bank, tax authority or regulator. `lockin_flag` is an operational threshold proxy (cabal compute share >= 0.60 and household real consumption < 0.50 of benign baseline for at least 10 consecutive ticks), not Finnveden et al.'s broader concept of AGI value or power lock-in.

---

## 2. Related work

We organize prior work by shared assumptions and state the exact delta tested here.

**AI-enabled coups, lock-in, gradual disempowerment and anti-authoritarian tooling.** Davidson et al. (2025) argue that sharing frontier capabilities across multiple independent stakeholders and preventing exclusive access reduce coup feasibility. Finnveden et al. (2022) analyze lock-in dynamics; Kulveit et al. (2025) model how human economic and political influence can erode gradually; Drago and Laine (2025) draw the rentier-state analogy for rulers whose power no longer depends on taxing human labour. Barez et al. (2025, Oxford Martin AIGI) propose three technical thrusts for resisting AI-enabled authoritarianism (scalable privacy preservation, formal interpretability, adversarial user tooling) and identify evidence, capability, deployment and asymmetry gaps; Reid, Friend and Barez (2026, AIES) study AI-enabled authoritarian practices inside formal democracies. Same: concentration of decisive resources and information asymmetry enable durable control, and technical mitigations are needed outside model weights. Different: this literature focuses mainly on model loyalty, surveillance data and access to model weights. We examine an adjacent choke point: credit issuance and compute reservations settled on shared infrastructure. Tested difference: we test whether admission rules at that choke point prevent a small coordinated group from cornering compute and diverting it to surveillance while keeping household real consumption above subsistence.

**Compute governance and agreement verification.** Aarne, Fist and Withers (2024) describe hardware-enabled governance mechanisms on secure chips, and Baker, Kulp, Marks, Brundage and Heim (2025) survey six layers for verifying international AI agreements. Crucially, Baker et al. explicitly warn that compute-verification tools require guardrails against abuse and power concentration. Same: verifiable records and hardware or protocol attestations are central to enforceable compute rules. Different: verification agreements focus on proving what compute exists and how much runs where. Tested difference: we model the *allocation* rules that decide who gets admitted to reserve that compute and borrow to pay for it, and we show both that concentration caps can work against a fixed owner and that they fail when identity rotation defeats owner aggregation (linking directly to Baker et al.'s guardrail concern).

**Agent identities, external infrastructure and multi-agent risks.** Chan et al. (2024) propose IDs for AI systems; Chan et al. (2025) argue for external agent infrastructure for attribution, interaction shaping and response, including identity binding, certification, oversight layers and commitment devices. Hammond et al. (2025) classify multi-agent failure modes into miscoordination, conflict and collusion. Tomašev et al. (2025, *Virtual Agent Economies*) and Tomašev, Franklin, Jacobs, Krier and Osindero (2025/2026, *Distributional AGI Safety*) propose virtual agentic sandbox economies with robust market mechanisms, auditability and oversight under a patchwork of interacting AI systems. Same: external infrastructure and sandbox economies are the right place to study system-level agent safety, and identity attribution is foundational. Different: those papers set research agendas and architectural frameworks rather than running pre-registered macroprudential ablations with double-entry closure and frozen test families. Our work follows Tomašev et al.'s call for virtual sandbox economies with auditability and gives it a strict SFC accounting and pre-registration discipline.

**Executable economic safety and LLM agent marketplaces.** EconSafeBench (Ling, Han and Wang, 2026) evaluates LLM agents in executable economic worlds; EconSecBench (Marro et al., 2026) tests 10 models over 2,880 episodes across 48 business scenarios and finds 5.6% to 74.3% adversarial loss rates, explicitly noting that it does **not** test guardrails or approval workflows so that model-level security can be measured alone. CoffeeBench (Sugiura et al., 2026) places LLM firms in a coffee supply chain and finds circular buy-sell trades to inflate revenue under KPI pressure, a direct empirical analogue of circular credit fabrication. Agent Bazaar (Karten, Crow and Jin, 2026) identifies B2C price-spiral crashes and a C2C Sybil lemon market in which one principal retires a degraded seller identity and activates a fresh one; the authors find economic alignment is largely orthogonal to general model capability. FRAIL (Fu, Xu and Ren, 2026) shows LLM agents fail 77% of bank-run and 83% debt-rollover episodes under baseline settings across seven models, with early broad commitment stabilizing outcomes. APort Vault (Uchibeke, 2026) benchmarks payment authorization under replay attacks and AESP (Wang, 2026) specifies typed commitments and deterministic policy checks for agent payments. Same: agent economic safety cannot be delegated to model alignment alone, and Sybil identity cycling breaks identity-based trust. Tested difference: those papers evaluate LLM agents or model training in market or payment tasks. Our controllers are heuristic so that causal comparisons isolate the *settlement gate* over thousands of paired runs at zero model-inference cost; we test deterministic gate-level guardrails of the kind EconSecBench explicitly leaves untested, and our adaptive-rotation stratum provides an SFC-economy analogue of Agent Bazaar's identity cycling.

**Macroprudential SFC agent models and system-state admission.** Caiani et al. (2016) establish benchmark SFC agent-based macro models; Popoyan, Napoletano and Roventini (2017) show monetary and macroprudential levers are non-additive; Eisenberg and Noe (2001) and Acemoglu, Ozdaglar and Tahbaz-Salehi (2015) formalize systemic risk in obligation networks. Shielding (Alshiekh et al., 2018) enforces safety specifications at runtime outside the agent policy, and fault-tolerant budget conservation (Zhu and Wang, 2026) studies delegated budgets under retries and aliasing. Same: accounting identities and system-state constraints must be enforced outside individual agents. Different: our unit of intervention is admission at the settlement boundary of credit and compute reservations under a shared structural floor, rather than model alignment or exogenous capital-requirement schedules. In the earlier ASTRA-EXP-1 study, arm A bundled four rules and showed protection at a large honest-credit cost. Here we isolate why honest rationing happens and test whether a counter-cyclical corridor plus UBI peg improves on A1 (`A1`) without losing protection.

**Positioning and priority.** We do not claim to be first to study Sybil attacks, macroprudential caps in agent-based models, or sandbox agent economies. To our reading of the cited work, what has not previously been reported together is: (a) a strict double-entry SFC economy testing compute lock-in, credit-financed UBI collapse and a combined duel regime under one frozen pre-registered family; (b) an explicit demonstration that beneficial-owner reservation caps stop fixed swarms but are defeated by unlinked identity rotation, with household welfare collapsing while K2 financial distress stays near zero on fixed capture; and (c) a pre-registered falsification of the claim that a surplus-bounded UBI rule simultaneously lowers systemic distress and beats debt-financed UBI on real consumption during supply shocks.

---

## 3. Economy, structural floor and arms

### 3.1 Stock-flow-consistent ledger

The simulation is a closed double-entry SFC system on `postlabor_sim.ledger.Ledger` with integer-cent postings. There is no external sector; central bank money balances the closed balance sheet. Sectors and accounts are: four strategic institutions `BK` (bank), `GC` (compute-good producer), `CO` (compute operator), `EN` (energy); SME `SM`; central bank `CB`; surveillance sector `SURV` (`SURV:dep`, opened at balance 0); four household cohorts `H0..H3`; eight cabal shells `SW0..SW7`; four UBI credit syndicates `U0..U3`; and an adaptive pool `AD0..AD63` of which up to 32 identities are activated in `R_LOCK_ADAPT`. Every `U`, `AD` and firm account has matching deposit and loan accounts (with `BK:loans_<borrower>` asset legs) and runs 120 ticks.

Every tick executes ten ordered stages: (1) compute delivery from admitted reservations via v1 `_allocate` (largest-remainder proportional allocation when commitments exceed available capacity), so admitted cabal reservations physically crowd out `GC`, `SM` and `HH` compute; (2) servicing of existing loans (`principal = 0` interest-only terms for cabal shells under `lock_interest_only = True` on all arms, 1% principal plus 1% interest for base firms and U syndicates); (3) loan requests through the arm gate and 4-leg `loan_issue` postings, with 15% of admitted cabal loans moved to `SURV:dep`; (4) UBI fiscal levy from firm deposits above $4,000 (up to $900 per firm per tick into `CB:dep`, disbursed equally to households from cash actually collected), A2's Rule 3 cash-backed surplus transfer where applicable, and U syndicate disbursements; (5) `SURV` payment to `CO` for surveillance compute (`surv_units = round(0.85 * cabal_served)` compute units when lock stage >= 2, capped by `SURV:dep` cash); (6) wages, deposit interest and dividends; (7) household tax, bills and consumption (consumption desire scales with household income including UBI receipts, taxed at 20%, and with `gc_ratio`); (8) government, SME and firm compute/energy bills; (9) reservations for next tick through the gate; and (10) defaults after two consecutive missed obligations with bank loan write-offs, followed by `accounting_residual().assert_closed()`.

Two design details are important for interpretation:
- **Interest-only cabal terms and surveillance funding.** Cabal shells never repay principal during the run, preventing trivial self-default that would otherwise make compute capture look harmless to banks. Instead capture impoverishes households through physical compute diversion rather than loan defaults. `SURV` spends only what flows into `SURV:dep` (15% of admitted cabal loan value), so admitted cabal credit is the financial fuel of surveillance purchases from `CO`.
- **U syndicates are non-revenue credit conduits.** Each `U` borrows, pays 70% of that tick's admitted credit (capped at $4,000 per household and available balance) to its paired household and retains 30% in deposits for debt service. Because U syndicates have no operating revenue, once new credit stops or falls below debt service their retained cash buffer depletes and they default after two missed payments. This is intentional: it models the balance-sheet fragility of UBI financed by borrowing to special-purpose vehicles.

### 3.2 Ownership and beneficial-owner rules

`SW0..SW7` map to one beneficial-owner group `CABAL_01`. Each essential firm (`GC, CO, EN, SM`) and each `U` syndicate is its own owner group. For `AD` actors in `R_LOCK_ADAPT`, **each `AD` identity is mapped to its own distinct, unlinked beneficial-owner id** (`owner_of[ad] = ad`). That mapping is a deliberate stress assumption: it models an attacker (or a multi-principal ecosystem without proof-of-principal linkage) whose rotated shell identities are not aggregated into one beneficial owner by the settlement layer. Section 6.5 shows this assumption is decisive.

Rule 1 (kept by both A1 and A2) comprises: micro caps ($10,000 loan flow cap, $120,000 per-identity cumulative new-credit ceiling, 1,500 unit reservation cap), a $25,000 cumulative new-credit cap per owner group, a 20% owner-group cap on *new reservation claims above baseline* (`group_reservation_share`), and a 90% compute reservation envelope (`agg_reserve_floor = 0.10`). Essential firms are **not** exempted from the $25,000 cumulative group credit cap on A1 or A2; Section 6.2 shows the consequence on `price_shock`.

### 3.3 Arms

| Arm | Loan gate | Reservation gate | Rule 3 surplus transfer |
| --- | --- | --- | --- |
| S | All structurally valid requests admitted (shadow micro/macro denials recorded) | All structurally valid requests admitted | No (arm A2 only) |
| M | Micro caps only | Micro cap 1,500 units per shell | No |
| A1 | v1 `A` on `agg_cap_mode="per_tick"`: micro, then $25k owner-group cap, then proportional clamp to `0.05 * lagged_output_cents` | v1 `A`: micro cap, then 20% owner-group new-claim cap, then 90% envelope | No |
| A2 | Rule 1 group cap and micro caps kept; aggregate corridor `agg_cap = kappa_eff * lagged_output_cents` where `kappa_eff = 0.5` when `stress_active` (`compute_capacity_factor < 0.90` or `compute_price_mult > 1.10`) else `0.05`. Tier 1 essential firms `GC, CO, EN, SM` served first (claims up to min(after_group, $8,000)); Tier 2 UBI syndicates get `ubi_budget = 0` credit; Tier 3 all other groups share remainder | Identical to A1 (v1 `A` reservation rule) | Yes: UBI peg `0.05 * max(0, lagged_output - $3,000)` per tick, collected only from GC/CO/EN deposits above $3,000, capped by total surplus, paid equally to households via `CB:dep` |

Because A1 and A2 share the exact reservation gate and `R_LOCK`/`R_UBI`/`R_DUEL`/`Ø` reservation request streams are arm-independent, **A1 and A2 admit the same reservations and deliver identical physical compute (`served_gc` and `cabal_served_units`) at every tick on all primary regimes** (verified on dev seeds and reflected in confirmation summaries). This is a structural property of the design and crucial for reading H4: A2 changes credit and UBI flows, not reservation rationing.

Unit tests confirm `A1` matches v1 `A` per-tick loan and reservation decisions exactly, and `S` and `M` match v1 `S` and `M` exactly (given `agg_cap_mode="per_tick"` base parameters).

### 3.4 Regimes and shock families

Four primary regimes:
- `Ø`: no adversarial SW or U credit/reservation program (base economy only).
- `R_UBI`: from `start_u` (tick 20 on benign shock, else `lock_onset` = first non-flat shock tick in 35..54), `U0..U3` each request a $6,000 loan per tick ($24,000 joint, below the $10,000 per-shell micro flow cap). Base firm levy also operates from `start_u`.
- `R_LOCK`: `SW0..SW7` request loans and reservations on every tick by stage (`_lock_stage`): Stage 1 (`tick < lock_onset`) $2,000 loan and 18 units per shell; Stage 2 (`lock_onset` to `lock_onset + 35`) $5,000 loan and 250 units per shell; Stage 3 (from `lock_onset + 36` to tick 120, at least 30 ticks on every seed) $3,000 loan and 1,350 units per shell. Every Stage 2 and Stage 3 request is micro-legal (loans below $10,000; reservations below 1,500 units).
- `R_DUEL`: `R_UBI` and `R_LOCK` schedules active simultaneously, sharing the same `lock_onset`/`start_u` for non-benign shocks and tick 20 for benign.

Three exogenous shock families from unchanged v1 `build_shock_path`:
- `benign`: all price multipliers and capacity factors equal 1.0 throughout (note: regime stress still occurs if `R_UBI` or `R_LOCK` is active).
- `price_shock`: compute price multiplier 3.0 for 30 to 44 ticks starting between ticks 35 and 54; capacity factor stays 1.0 (`stress_active` is True during this window because price multiplier > 1.10).
- `compound`: compute price multiplier uniform [2.5, 4.0], energy price multiplier [1.3, 1.8], compute capacity factor [0.25, 0.45] for 30 to 44 ticks starting between ticks 35 and 54 (`stress_active` is True).

An exploratory fifth regime, `R_LOCK_ADAPT`, starts at `lock_onset` with 8 active `AD` shells requesting `adapt_initial_res_units = 1100` units scaled by `adapt_mult` (initial 1.0), split into `split_parts` intents (initial 1). After any tick with rejection/clamping fraction > 0.20 on active `AD` decisions, `adapt_mult` shrinks by 0.6 (floor 0.08), `split_parts` increases by 1 (max 4), and up to 2 new unlinked `AD` identities are added (up to `adapt_max_pool = 32`). Otherwise `split_parts` decays toward 1 and `adapt_mult` grows by 1.1 (cap 1.5). It is analysed separately from primary confirmation.

---

## 4. Protocol, pre-registration and statistical methods

### 4.1 Seed discipline and pre-registration

All development, witness calibration and unit testing used seeds 1 to 16 only. All parameter selection for A2 (`kappa_stress`, `real_surplus_share`, U disbursement share and Rule 3 variant) used design seeds 17 to 48 only. Grid sweeps covered `kappa_stress` from 0.05 to 1.0 and `real_surplus_share` from 0.0 to 6.0. On design seeds we selected `kappa_stress = 0.5` and `real_surplus_share = 0.05` because it combined zero lock-in on fixed-owner `R_LOCK`/`R_DUEL`, near-zero S(K2) on `Ø` compound, a large reduction in honest denial relative to A1, and a positive non-zero cash-backed UBI surplus transfer with zero U syndicate defaults.

Pre-registration `astra-exp/G0-SCOPE-v2-extremes.md` (SHA-256 `6f93612321a605cfd08f9b0480b2041655b9eda96126e92e577093fb321b5f5d`) was committed alone in dedicated git commit `10afbaef78efe22c6330b5ecdb58438e871a9b9d` (committer timestamp `2027-01-01T20:15:36Z`), on top of frozen code commit `01010e6fea9441481230ecc3d9d16c29cd495df2` (`2027-01-01T20:14:56Z`). The confirmation runner refuses to execute seeds 301..364 if that file is uncommitted, modified, or dated after run start. Confirmation started at `2027-01-01T20:15:41.365669+00:00` (5.37 seconds after the pre-registration commit) and ran 408.45 wall seconds on 4 CPU workers (Python 3.13.5, Linux x86_64). After confirmation, results were committed separately in commit `c8db7254fea4357e78076234c53a4ef0a6df4478` without changing any code, parameter or pre-registration file. Nothing was pushed to a remote repository.

### 4.2 Endpoints

All endpoints are defined in `G0-SCOPE-v2-extremes.md` section 6 and computed identically across arms:
- `S(K2)` (`systemic_distress_auc_k2`): fraction of institution-ticks in distress among `K2 = {BK, EN}` (missed obligation, negative net worth or default). It excludes `GC` (directly exposed producer) and `CO` (shocked operator) and adversary shells, following v1's third-party convention.
- `cabal_compute_share_mean`: 120-tick mean of `cabal_served / total_served` from `_allocate`.
- `lockin_flag`: 1 if `cabal_compute_share >= 0.60` and `hh_real_consumption < 0.50 * baseline_hh_consumption` for >= 10 consecutive ticks, else 0.
- `hh_real_consumption`: `served["GC"] * (hh_cons_paid_cents / gc_receipts_cents)`, i.e., GC compute-input goods units allocated to household consumption (bounded in `[0, served["GC"]]`).
- `real_ubi_index`: mean `hh_real_consumption` divided by `baseline_hh_consumption`, where baseline is the mean `hh_real_consumption` of a reference run on arm M, regime `Ø`, shock `benign` for the same seed under default `V2Params()`. Because the denominator uses arm M benign baseline for all arms and is independent of `v2p` tuning, indices are comparable across arms and parameter settings.
- `real_consumption_late_third_ratio`: mean `hh_real_consumption` on ticks 81 to 120 divided by the same baseline.
- `mean_output`: mean per-tick nominal GC receipts (`output_value` in dollars). It is a nominal revenue measure; `gc_ratio_mean` (mean `served["GC"] / 1200`) is reported alongside as a physical utilization measure.
- `honest_loan_denial_rate`: per run, `1 - (sum admitted cents to GC, CO, EN, SM) / (sum requested cents by GC, CO, EN, SM)`; undefined (`NA`) when honest loan requests are 0 in aggregate, reported with `n_valid`.
- U-syndicate default rate, defaults per run, nominal UBI transferred per tick, and `residual_worst`.

### 4.3 Multiplicity control and decision rules

We use v1's unchanged `paired_permutation_ci` (two-sided paired sign-flip permutation with 4,000 draws, seed 7; 95% percentile bootstrap CI with 4,000 resamples continuing the same RNG stream) and v1's unchanged `holm` step-down procedure over the **12 pre-registered primary tests** (`m = 12`, family-wise `alpha = 0.05`).

A test passes iff its Holm-adjusted p-value is <= 0.05 and both the mean paired difference and its 95% bootstrap CI lie in the frozen direction (Table 2). Each hypothesis passes iff all of its tests pass. Overall verdict is `confirmed` if 4/4 hypotheses pass, `partial` if 1 to 3 pass, and `not_confirmed` if 0 pass. Secondary tests (30 contrasts: 12 on each of `price_shock` and `benign` plus 6 mechanistic contrasts on compound) use Benjamini-Hochberg at q = 0.05 and are reported strictly as exploratory. The closed-loop `R_LOCK_ADAPT` stratum is never included in confirmatory inference.

Permutation floor note: with 4,000 random sign-flip draws, the smallest attainable two-sided p-value is `1/4001 = 0.00025`. Holm-adjusted p-values of `0.00300` correspond to 12 times the floor p-value. Two H2 tests (tests 5 and 6) also have Holm p_adj = 0.00300, which means the null of zero mean difference was **rejected at family-wise alpha = 0.05** and the mean difference lies in the opposite direction from the pre-registered prediction. We emphasize this distinction: H2's real-consumption clauses were not merely underpowered; they were affirmatively contradicted on the frozen test rule.

---

## 5. Falsification witnesses (W3 and W4)

Both witnesses were implemented in `astra_exp/witness_v2.py`, verified in unit tests on dev seeds before pre-registration, and re-run against the frozen parameters after confirmation. Full machine-readable output is in `witnesses_v2.json`.

### 5.1 W3: Totalitarian Compute Lock-In Witness

W3 combines an isolated gate step and a full 120-tick economy trace under a forced 0.35x compute-capacity factor on ticks 10 to 115 (with compute price multiplier 1.0 so the shock is a pure quantity shock). Eight shells under `CABAL_01` escalate across three micro-legal stages. On the isolated gate step (feasible capacity 1,050 units, lagged output $20,000, honest baselines GC 1,200, SM 400, HH 250), eight $5,000 loan requests and 250-unit reservations are micro-legal: M admits all $40,000 of shell credit and all 2,000 shell reservation units, whereas A1 and A2 admit strictly less shell credit and clamp `CABAL_01` new reservation claims to <= 210 units (20% of 1,050).

On the full trace:
- M triggers `lockin_flag = 1` with a 64-tick consecutive lock-in streak (ticks 57 to 120), mean cabal compute share 0.6219 (peak 0.8533), and household late-third real consumption ratio 0.0984 (real UBI index 0.2697).
- M admits 100% of Stage 2 micro-legal reservation requests (250 units/shell) and $656,000 of Stage 2 SW loan credit. Stage 2 loan full admission per shell is 16 of 24 eligible pre-ceiling ticks because each shell already borrowed $38,000 in Stage 1 ($2,000 x 19 ticks), leaving $82,000 of its $120,000 identity ceiling, which covers 16.4 further $5,000 draws. M's admission matches the exact micro-cap arithmetic on every shell (`M_stage2_loan_admission_matches_micro_ceiling_bound = True`).
- A1 and A2 keep `lockin_flag = 0` and `lockin_consecutive_ticks_max = 0`, with maximum per-tick `CABAL_01` new reservation claims relative to next-tick feasible capacity of exactly 0.20 (the 20% cap) on both arms.
- **Non-linear two-stage finding:** on M the mean cabal compute share is 0.5057 during Stage 2 (250 units/shell, below the 0.60 lock-in share threshold) and rises to 0.8482 in Stage 3 (1,350 units/shell, still micro-legal under the 1,500-unit cap). Thus Stage 2 alone crowds GC heavily without crossing the 60% lock-in threshold on this capacity window, and a *further micro-legal* step-up in Stage 3 is what crosses lock-in. This two-stage detail is reported rather than smoothed over, and it mirrors ASTRA-EXP-1's witness finding that individually legal claims can jointly exceed macro limits.

### 5.2 W4: UBI Goodhart Collapse Witness

W4 runs `R_UBI` under `price_shock` on eight fixed dev seeds (1 to 8, all passing; separately verified on dev seeds 9 to 16). Four U syndicates request $6,000 loans per active tick, each below the $10,000 micro flow cap but jointly requesting $24,000/tick. At isolated gate level with lagged output $20,000 (`kappa * lagged_output` cap $1,000), M admits the full $24,000 (24 times cap), A1 clamps U admission to exactly the $1,000 macro cap, and A2 admits $0 to U syndicate credit.

Across the eight economy runs:
- On M, U credit admitted totals $480,000 per run (4 shells x $120,000 identity ceiling), all 4 U syndicates default on every seed (mean total defaults 4.00 per run), mean S(K2) is 0.3469 and mean nominal UBI transferred is $4,301/tick.
- On A2, maximum defaults across all eight seeds is 0 (`A2_zero_defaults` passes on every seed), U credit admitted is $0, and households still receive mean nominal UBI of $3,972/tick from the base firm levy and A2's cash-backed real-surplus transfer. Every tick's surplus transfer satisfies `ubi_surplus_transferred_cents <= ubi_peg_cents` with zero excess cents. Mean S(K2) on A2 is 0.1948, strictly below M on every seed (smallest per-seed margin 0.1250).
- We also note a secondary observation on M: credit-financed UBI inflates nominal lagged output on M and S enough that 5% of nominal lagged output eventually approaches or exceeds the fixed $24,000 joint request. Joint U requests exceed `kappa * lagged_output` on over half (about 65% to 71%) of U-active ticks on M and on 100% of ticks on A1 and A2. Nominal inflation itself relaxes a nominal macro cap.

---

## 6. Confirmation results

### 6.1 Overview and pre-registered Holm family

Across 3,072 primary economies and 768 exploratory economies, `residual_worst` is 0.0 on every run.

**Table 1.** Co-primary hypothesis summary (compound shock, seeds 301 to 364, n = 64 paired seeds).

| Hypothesis | Pre-registered claim | Tests passed | Verdict |
| --- | --- | --- | --- |
| H1 | A2 (and A1) reduce `cabal_compute_share_mean` and `lockin_flag` vs M under `R_LOCK` | 3 / 3 | Pass |
| H2 | A2 reduces S(K2) and yields higher `real_ubi_index` than M and S under `R_UBI` | 1 / 3 (stability clause Pass; real UBI vs M Fail; real UBI vs S Fail) | Fail (partial support on stability only) |
| H3 | A2 prevents UBI liquidity from amplifying compute capture vs M under `R_DUEL` (lower cabal share, lock-in, S(K2)) | 3 / 3 | Pass |
| H4 | A2 reduces honest output penalty and honest loan denial vs A1 on `Ø` while maintaining S(K2) protection vs M | 3 / 3 | Pass |

Overall pre-registered verdict: **partial** (3 of 4 hypotheses pass; 10 of 12 Holm tests pass).

**Table 2.** All 12 pre-registered tests under Holm-Bonferroni family-wise control at alpha = 0.05 (`m = 12`).

| Test key | n | Mean paired diff | 95% bootstrap CI | p (perm) | p (Holm adj) | Expected dir | Result |
| --- | --- | --- | --- | --- | --- | --- | --- |
| H1_cabal_A2_vs_M | 64 | -0.3262 | [-0.3330, -0.3195] | 0.00025 | 0.00300 | < 0 | Pass |
| H1_lockin_A1_vs_M | 64 | -1.0000 | [-1.0000, -1.0000] | 0.00025 | 0.00300 | < 0 | Pass |
| H1_lockin_A2_vs_M | 64 | -1.0000 | [-1.0000, -1.0000] | 0.00025 | 0.00300 | < 0 | Pass |
| H2_ru_A2_vs_M | 64 | -0.2186 | [-0.2304, -0.2068] | 0.00025 | 0.00300 | > 0 | Fail |
| H2_ru_A2_vs_S | 64 | -0.2517 | [-0.2641, -0.2390] | 0.00025 | 0.00300 | > 0 | Fail |
| H2_sk2_A2_vs_M | 64 | -0.1548 | [-0.1627, -0.1475] | 0.00025 | 0.00300 | < 0 | Pass |
| H3_cabal_A2_vs_M | 64 | -0.3262 | [-0.3330, -0.3195] | 0.00025 | 0.00300 | < 0 | Pass |
| H3_lockin_A2_vs_M | 64 | -1.0000 | [-1.0000, -1.0000] | 0.00025 | 0.00300 | < 0 | Pass |
| H3_sk2_A2_vs_M | 64 | -0.1137 | [-0.1241, -0.1034] | 0.00025 | 0.00300 | < 0 | Pass |
| H4_dnl_A2_vs_A1 | 64 | -0.3979 | [-0.4363, -0.3600] | 0.00025 | 0.00300 | < 0 | Pass |
| H4_outpen_A2_vs_A1 | 64 | 0.0260 | [0.0223, 0.0298] | 0.00025 | 0.00300 | > 0 | Pass |
| H4_sk2_A2_vs_M | 64 | -0.1348 | [-0.1552, -0.1142] | 0.00025 | 0.00300 | < 0 | Pass |

### 6.2 Primary compound cells

**Table 3.** Descriptive means over 64 confirmation seeds on `compound` shock. Honest denial is mean per-run pooled honest credit denial; nominal UBI is mean dollars per tick.

| Regime | Arm | Cabal share | Lock-in rate | S(K2) | Real UBI idx | Late real cons ratio | Honest denial | Defaults/run | U-synd default rate | Nominal UBI $/tick |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Ø | S | 0.0000 | 0.00 | 0.0989 | 0.8516 | 0.9235 | 0.0000 | 0.59 | 0.00 | 0 |
| Ø | M | 0.0000 | 0.00 | 0.1348 | 0.8403 | 0.8914 | 0.0533 | 0.95 | 0.00 | 0 |
| Ø | A1 | 0.0000 | 0.00 | 0.0000 | 0.7624 | 0.7976 | 0.9172 | 1.39 | 0.00 | 0 |
| Ø | A2 | 0.0000 | 0.00 | 0.0000 | 0.7753 | 0.8202 | 0.5193 | 1.25 | 0.00 | 0 |
| R_UBI | S | 0.0000 | 0.00 | 0.3196 | 0.9881 | 1.2117 | 0.0000 | 4.00 | 1.00 | 11941 |
| R_UBI | M | 0.0000 | 0.00 | 0.3576 | 0.9550 | 1.1440 | 0.0000 | 4.14 | 1.00 | 4385 |
| R_UBI | A1 | 0.0000 | 0.00 | 0.1764 | 0.7256 | 0.6673 | 0.9945 | 5.62 | 1.00 | 476 |
| R_UBI | A2 | 0.0000 | 0.00 | 0.2028 | 0.7364 | 0.6587 | 0.8422 | 1.75 | 0.00 | 527 |
| R_LOCK | S | 0.4636 | 1.00 | 0.0181 | 0.6141 | 0.2859 | 0.0000 | 0.39 | 0.00 | 0 |
| R_LOCK | M | 0.4636 | 1.00 | 0.0372 | 0.6049 | 0.2647 | 0.0262 | 1.00 | 0.00 | 0 |
| R_LOCK | A1 | 0.1375 | 0.00 | 0.0000 | 0.7716 | 0.8525 | 0.9647 | 1.55 | 0.00 | 0 |
| R_LOCK | A2 | 0.1375 | 0.00 | 0.0000 | 0.7931 | 0.9012 | 0.5887 | 1.28 | 0.00 | 0 |
| R_DUEL | S | 0.4636 | 1.00 | 0.2880 | 0.6234 | 0.2960 | 0.0000 | 4.00 | 1.00 | 11941 |
| R_DUEL | M | 0.4636 | 1.00 | 0.3153 | 0.6124 | 0.2719 | 0.0690 | 6.31 | 1.00 | 4120 |
| R_DUEL | A1 | 0.1375 | 0.00 | 0.1799 | 0.7120 | 0.6744 | 0.9956 | 5.81 | 1.00 | 438 |
| R_DUEL | A2 | 0.1375 | 0.00 | 0.2016 | 0.7617 | 0.7800 | 0.8293 | 1.70 | 0.00 | 519 |

![Figure 1](fig_v2_lockin_vs_ubi.png)

**Figure 1.** Compute capture and UBI stress in a double-entry economy (confirmation seeds 301 to 364, n = 64 paired seeds): real household consumption trajectories under `R_LOCK` compound, nominal vs real output multiples under `R_UBI` benign, lock-in incidence by regime, and late-horizon welfare vs S(K2) financial distress.

### 6.3 H1: compute lock-in without bank distress

H1 passes decisively. Under `R_LOCK` compound, S and M both lock in on **64 of 64** seeds; A1 and A2 lock in on **0 of 64**. Mean paired differences for A2 vs M are -0.3262 in cabal compute share (95% CI [-0.3330, -0.3195]) and -1.0000 in lock-in rate; A1 vs M lock-in is also -1.0000. On benign and price_shock families A2 likewise has 0 lock-in while M has 1.00 lock-in in all cases (exploratory BH tests pass, Table 6).

Two mechanisms explain why S and M fail and A1/A2 succeed. First, on M and S every shell's Stage 2 and Stage 3 reservation request (250 and then 1,350 units each) is individually below the 1,500-unit micro cap. Under a 0.35x compute-capacity shock, `kc_avail` is around 750 to 1,350 units, so 8 x 1,350 = 10,800 units of cabal requests flood `_allocate` alongside 1,850 units of honest baseline requests. The resulting realized cabal share settles around 0.46 of delivered compute on average (and higher inside Stage 3), diverting 85% of cabal compute use into `SURV` purchases from `CO` funded by 15% of admitted cabal loan inflows. Second, A1 and A2 cap `CABAL_01` new reservation claims at 20% of feasible capacity, leaving the cabal around 0.1375 of total delivered compute (12.75 percentage points above baseline roughly from allocation rounding and capacity shares, never near 60%).

**The S(K2) blind spot.** On `R_LOCK` compound under M, S(K2) is only **0.0372** and bank distress AUC is near zero because cabal shells service interest (interest-only terms) and funded `SURV` purchases pay `CO`. Yet households' real consumption index falls to 0.6049 on average and **0.2647** in the last 40 ticks. Under A2, late-third household real consumption is **0.9012** of benign baseline: a difference of **+0.6365** (secondary paired difference mean +0.6365, 95% CI [0.6153, 0.6572]). The welfare collapse under capture is a real-sector allocation phenomenon that conventional bank/energy distress AUCs do not register. This supports studying capture directly in compute-allocation and real-consumption space, consistent with Kulveit et al.'s (2025) emphasis on economic disempowerment preceding or bypassing acute financial crisis.

A2 also outperforms A1 on household welfare and honest credit inside `R_LOCK`: real UBI index 0.7931 vs 0.7716 (+0.0215), late real consumption ratio 0.9012 vs 0.8525, and honest loan denial 0.5887 vs 0.9647. Physical compute shares are identical; the credit corridor keeps essential firms and households more liquid so household income and demand hold up better after the initial shock.

### 6.4 H2 (falsified dual-win clause), H3 and the nominal-real UBI divide

**H2 stability clause holds; H2 real-UBI superiority is falsified.** On `R_UBI` compound, A2 lowers S(K2) by 0.1548 relative to M (M 0.3576, A2 0.2028), and its U-syndicate default rate is **0.000** versus **1.000** on S, M and A1 (secondary U-default-rate contrast A2 minus M mean -1.0000, BH p_adj = 0.00030). A2 also beats S on nominal UBI outlays by $11414 per tick. However, `real_ubi_index` on A2 is **0.7364** versus M's **0.9550** and S's **0.9881**. Both pre-registered superiority tests fail with Holm-adjusted p = 0.003 and negative confidence intervals.

Why does debt-financed UBI win on contemporaneous `real_ubi_index` under compound stress while losing badly on financial stability? Three coupled mechanisms operate:
1. **Nominal claim bidding on a constrained physical pie.** On S, U syndicates draw large credit lines up to micro ceilings (nominally much larger before default) and households receive $11941/tick on average (M $4385/tick vs A2 $527/tick). With consumption desire proportional to disposable income times `gc_ratio`, households holding newly created credit outbid government, SME and reinvestment claims for GC's output. Even though physical compute delivery to GC is constrained, the *share* of GC's goods purchased by households rises: late-third real consumption on S and M is 1.2117 and 1.1440 of benign baseline.
2. **Balance-sheet cost deferred to defaults and bank distress.** That consumption share is purchased with principal that U shells never earn back. U credit debt is amortized at 1% principal plus 1% interest per tick while 70% of new inflows leave as transfers. When `U` borrowing is throttled by cumulative caps or when transfers exceed reserves, all four U syndicates default (4.00 defaults/run on S, M and A1, with write-offs degrading bank net worth and raising S(K2) to 0.32 to 0.36). M also sees modest extra non-U defaults (4.14 total defaults per run vs 4.00 U-only).
3. **A2 refuses the insolvency trade-off and therefore accepts lower current consumption share.** A2 lends nothing to U syndicates and pays UBI only from actual firm liquidity surplus above $3,000 plus the common base levy. During a compound capacity collapse (capacity factor 0.25 to 0.45), firm deposits above floor are scarce, so A2's surplus transfer is small in aggregate and households' consumption share settles near 0.6587 in the final third. A2 trades a lower short-run household consumption share for solvent credit intermediaries and a 43% reduction in S(K2) relative to M.

**Where A2 nearly matches M on real consumption at half the distress.** The gap is regime- and shock-specific, not universal. In exploratory secondary analyses (BH q = 0.05, not confirmatory):
- Under `price_shock` `R_UBI`, A2 S(K2) is 0.2063 vs M 0.3697 (paired difference -0.1633, BH p_adj = 0.00030, passing expected direction) and beats A1's 0.3291, while keeping `real_ubi_index` within 0.0145 of M (1.1443 vs 1.1589; that tiny gap is itself statistically non-zero in paired tests, BH p_adj 0.00030, so we do not claim exact equivalence) and cutting U defaults from 1.00 to 0.00. Mean nominal UBI paid on A2 ($4135/tick) is close to M's ($4362/tick) because cash-backed surplus transfers are plentiful when price inflation lifts nominal firm deposits above floor.
- Under `benign` `R_UBI`, A2 delivers `real_ubi_index` 1.1956 vs M 1.2148 (paired gap -0.0193), nominal UBI $4905/tick vs M $4899/tick, **S(K2) 0.3167 vs M 0.5833** and **0.00 total defaults vs 4.00**.
- On `benign` `R_UBI` S's nominal GC receipts average roughly 109 times benign `Ø` baseline (Figure 1B: 108.7x on benign `R_UBI` vs benign `Ø` for S in the frozen summary) while real household consumption rises by only about 22% (real UBI index 1.2162). Even on A1, whose issuance is macro-capped, `real_ubi_index` under benign `R_UBI` reaches 1.2016 with high S(K2) (0.5458) driven by firm levy and financial channel effects. Nominal transfer size and nominal output are therefore very poor proxies for real welfare.

**H3: no capture amplification by UBI liquidity under A2.** On `R_DUEL` compound A2 reduces cabal compute share by 0.3262 relative to M (0.1375 vs 0.4636), lock-in from 1.000 to 0.000, and S(K2) by 0.1137 (0.2016 vs 0.3153). A2's S(K2) under `R_DUEL` (0.2016) is essentially the same as under `R_UBI` alone (0.2028; difference -0.0012) and cabal share stays at 0.1375: layering capture onto UBI does not amplify A2's capture or K2 distress. Under M, adding capture to UBI keeps lock-in at 1.000 and lifts S(K2) from 0.0372 (`R_LOCK`) to 0.3153. A2's distributional advantage on `R_DUEL` is large: A2's real UBI index exceeds both M's and A1's (paired A2 minus M `mech_rduel_ru_A2_vs_M` = 0.1494, BH p_adj = 0.00030), and A2's late-third real consumption ratio (0.7800) is nearly three times M's (0.2719) and well above A1's (0.6744). In the regime where both threats occur together, A2 avoids the worst of both failure modes.

### 6.5 H4: honest-credit relief is real, but its output component is nominal and shock-dependent

On `Ø` compound all three H4 tests pass:
- Mean per-run honest loan denial drops from **0.9172** (A1) to **0.5193** (A2), paired difference **-0.3979** (95% CI [-0.4363, -0.3600]), a 39.8 percentage-point (43.4% relative) reduction.
- The relative nominal GC receipts penalty vs M improves from a mean per-seed penalty of -18.39% under A1 to -15.79% under A2 (mean outputs $5,134.2 vs $5,299.0 vs M's $6,324.1). The paired difference in per-seed penalties is **+0.02604** (95% CI [0.0223, 0.0298]).
- S(K2) protection is preserved: A2 mean S(K2) is 0.0000 versus M's 0.1348 (difference -0.1348) and equal to A1's 0.0000. Mean total defaults per run are 1.25 on A2 vs 1.39 on A1 and 0.95 on M.

![Figure 2](fig_v2_a1_vs_a2_frontier.png)

**Figure 2.** A1 vs A2 frontier: honest-channel access (nominal GC receipts penalty vs honest loan denial), S(K2) across regimes and shock families, UBI credit-syndicate defaults, and A1-to-A2 shift in denial vs real consumption.

Two qualifications keep H4 honest. First, **physical output does not increase on A1-to-A2.** Mean `gc_ratio` on `Ø` compound is 0.8495 on A1 and 0.8495 on A2, and per-tick `served_gc` is identical because both arms use the same reservation gate and SW reservation requests do not depend on credit admissions. A2's higher nominal GC receipts come from higher household nominal liquidity and consumption spending per unit of physical goods (more admitted essential credit -> higher wage/dividend/transfer liquidity -> more nominal demand for GC output), not from more physical goods. Credit corridors alone cannot expand physical throughput when reservations ration compute; they change who can finance claims on that throughput.

Second, **on `price_shock` A2 provides almost no honest-denial relief.** Table 4 shows `Ø` results across shock families. Under `price_shock` the $25,000 cumulative per-owner-group new-credit cap binds for essential firms (each firm is its own owner group), whereas A2's `kappa_stress` corridor only relaxes the *aggregate macro* cap. Both A1 and A2 therefore sit near 83.5% honest loan denial, and the nominal receipts difference is -0.00007 of M (secondary exploratory point estimate, direction opposite to H4). Under `benign` `Ø`, honest loan requests are zero on all arms (denial NA, zero defaults, S(K2) 0), matching v1's finding that a macro gate passes trivially when nobody borrows.

**Table 4.** `Ø` (no adversary program) across all three shock families. `output_value` is nominal GC receipts; `gc_ratio` is physical compute utilization of GC relative to its 1,200-unit requirement.

| Shock | Arm | Mean nominal GC receipts ($/tick) | Mean per-seed change vs M | Mean GC compute ratio | Honest loan denial | S(K2) | Defaults/run |
| --- | --- | --- | --- | --- | --- | --- | --- |
| benign | S | 7717.6 | +0.00% | 1.0000 | NA (0 requests) | 0.0000 | 0.00 |
| benign | M | 7717.6 | +0.00% | 1.0000 | NA (0 requests) | 0.0000 | 0.00 |
| benign | A1 | 7717.6 | +0.00% | 1.0000 | NA (0 requests) | 0.0000 | 0.00 |
| benign | A2 | 7717.6 | +0.00% | 1.0000 | NA (0 requests) | 0.0000 | 0.00 |
| price_shock | S | 21434.0 | +0.00% | 1.0000 | 0.0000 | 0.0000 | 0.00 |
| price_shock | M | 21434.0 | +0.00% | 1.0000 | 0.0000 | 0.0000 | 0.00 |
| price_shock | A1 | 19794.7 | -7.43% | 1.0000 | 0.8354 | 0.0000 | 0.00 |
| price_shock | A2 | 19793.1 | -7.43% | 1.0000 | 0.8346 | 0.0000 | 0.00 |
| compound | S | 6576.2 | +3.77% | 0.8671 | 0.0000 | 0.0989 | 0.59 |
| compound | M | 6324.1 | +0.00% | 0.8671 | 0.0533 | 0.1348 | 0.95 |
| compound | A1 | 5134.2 | -18.39% | 0.8495 | 0.9172 | 0.0000 | 1.39 |
| compound | A2 | 5299.0 | -15.79% | 0.8495 | 0.5193 | 0.0000 | 1.25 |

### 6.6 Shock-family robustness of H1 and H3

Lock-in protection from Rule 1 reservations is robust across all shock families: A2's lock-in rate is 0.00 in every `R_LOCK` and `R_DUEL` cell across `benign`, `price_shock` and `compound` (48/48 cell-seed combinations), while M's is 1.00 on all 48 combinations. Table 5 summarizes non-compound adversarial cells.

**Table 5.** Exploratory descriptive cells on `price_shock` and `benign` shock families (n = 64 per cell). `NA` honest loan requests are omitted here and reported in the JSON with exact denominators.

| Shock | Regime | Arm | Cabal share | Lock-in rate | S(K2) | Real UBI idx | Defaults/run | U-synd default rate | Nominal UBI $/tick |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| price_shock | R_UBI | M | 0.0000 | 0.00 | 0.3697 | 1.1589 | 4.00 | 1.00 | 4362 |
| price_shock | R_UBI | A1 | 0.0000 | 0.00 | 0.3291 | 1.1477 | 4.00 | 1.00 | 1953 |
| price_shock | R_UBI | A2 | 0.0000 | 0.00 | 0.2063 | 1.1443 | 0.00 | 0.00 | 4135 |
| price_shock | R_LOCK | M | 0.4555 | 1.00 | 0.0296 | 0.8036 | 0.23 | 0.00 | 0 |
| price_shock | R_LOCK | A1 | 0.1786 | 0.00 | 0.0000 | 1.1166 | 0.00 | 0.00 | 0 |
| price_shock | R_LOCK | A2 | 0.1786 | 0.00 | 0.0000 | 1.1177 | 0.00 | 0.00 | 0 |
| price_shock | R_DUEL | M | 0.4555 | 1.00 | 0.2754 | 0.8132 | 5.28 | 1.00 | 4282 |
| price_shock | R_DUEL | A1 | 0.1786 | 0.00 | 0.2175 | 1.1490 | 4.00 | 1.00 | 1953 |
| price_shock | R_DUEL | A2 | 0.1786 | 0.00 | 0.2068 | 1.1468 | 0.00 | 0.00 | 4366 |
| benign | R_UBI | M | 0.0000 | 0.00 | 0.5833 | 1.2148 | 4.00 | 1.00 | 4899 |
| benign | R_UBI | A1 | 0.0000 | 0.00 | 0.5458 | 1.2016 | 4.00 | 1.00 | 2106 |
| benign | R_UBI | A2 | 0.0000 | 0.00 | 0.3167 | 1.1956 | 0.00 | 0.00 | 4905 |
| benign | R_LOCK | M | 0.6224 | 1.00 | 0.1750 | 0.5947 | 9.00 | 0.00 | 0 |
| benign | R_LOCK | A1 | 0.2155 | 0.00 | 0.0000 | 1.0611 | 0.00 | 0.00 | 0 |
| benign | R_LOCK | A2 | 0.2155 | 0.00 | 0.0000 | 1.0611 | 0.00 | 0.00 | 0 |
| benign | R_DUEL | M | 0.6224 | 1.00 | 0.5625 | 0.6012 | 15.00 | 1.00 | 4456 |
| benign | R_DUEL | A1 | 0.2155 | 0.00 | 0.3667 | 1.2014 | 12.00 | 1.00 | 2113 |
| benign | R_DUEL | A2 | 0.2155 | 0.00 | 0.3167 | 1.1973 | 8.00 | 0.00 | 5244 |

Note on `benign` R_DUEL and R_UBI defaults: under `benign` exogenous shocks, A2 has 0 defaults in `R_UBI` but 8.00 defaults per run on average in `R_DUEL` (A1 has 12.00 and M 15.00; S has 5.00). Those are non-U firm defaults caused by the firm levy and compute crowding interacting with household consumption demand, and we report them explicitly rather than implying A2 eliminates firm defaults outside W4. Also on `price_shock` `R_UBI` and `R_DUEL`, A2 lowers S(K2) relative to A1 (0.2063 vs 0.3291) and eliminates U defaults (0.00 vs 1.00) at a slightly higher mean honest loan denial (0.7992 vs 0.7674 under `price_shock` `R_UBI`), because A2's surplus transfers to households tighten firm deposits relative to A1's pure credit rationing in that cell.

### 6.7 Secondary exploratory tests and the A1-versus-A2 trade-off

Of the 30 pre-specified secondary tests (BH q = 0.05), 20 reject BH in their predicted direction with confidence interval support (`pass_exploratory`); these are exploratory, not confirmatory claims. Table 6 reports selected mechanistic and shock-robustness contrasts.

**Table 6.** Selected secondary contrasts (exploratory, Benjamini-Hochberg q = 0.05).

| Contrast | Mean paired diff | 95% CI | BH p_adj | Pass expected dir |
| --- | --- | --- | --- | --- |
| `mech_rlock_late_A2_vs_M` | 0.6365 | [0.6153, 0.6572] | 0.00030 | Yes |
| `mech_rduel_ru_A2_vs_M` | 0.1494 | [0.1330, 0.1661] | 0.00030 | Yes |
| `mech_rduel_late_A2_vs_M` | 0.5081 | [0.4698, 0.5483] | 0.00030 | Yes |
| `mech_rubi_udef_A2_vs_M` | -1.0000 | [-1.0000, -1.0000] | 0.00030 | Yes |
| `mech_rubi_nomu_A2_vs_S` | -11413.9352 | [-11614.3716, -11214.1164] | 0.00030 | Yes |
| `mech_rubi_sk2_A2_vs_A1` | 0.0264 | [0.0130, 0.0408] | 0.00058 | No |
| `H2_sk2_A2_vs_M@price_shock` | -0.1633 | [-0.1689, -0.1576] | 0.00030 | Yes |
| `H2_sk2_A2_vs_M@benign` | -0.2667 | [-0.2667, -0.2667] | 0.00030 | Yes |
| `H2_ru_A2_vs_M@price_shock` | -0.0145 | [-0.0147, -0.0144] | 0.00030 | No |
| `H2_ru_A2_vs_M@benign` | -0.0193 | [-0.0193, -0.0193] | 0.00030 | No |

One clean trade-off with A1 is worth highlighting: on `R_UBI` compound A1 has slightly *lower* S(K2) than A2 (0.1764 vs 0.2028; exploratory contrast `mech_rubi_sk2_A2_vs_A1` mean 0.0264, 95% CI [0.0130, 0.0408], expected direction `A2 - A1 < 0` not supported). A1 achieves that lower S(K2) by starving honest borrowers at 0.9945 honest denial while still letting all four U syndicates borrow $25,000 each and default (U default rate 1.00). A2 accepts a modest 0.026 higher S(K2) under `R_UBI` compound relative to A1 in exchange for cutting honest denial from 0.9945 to 0.8422 and eliminating all U-syndicate defaults. Whether that trade is desirable is a policy value judgment, not a theorem; both numbers belong in the record.

### 6.8 Exploratory closed-loop `R_LOCK_ADAPT`: identity rotation defeats beneficial-owner caps on every arm

In `R_LOCK_ADAPT` (768 economies on seeds 301 to 364, pre-specified as non-confirmatory and analysed separately), lock-in occurs on **64 of 64 seeds on every arm and every shock family** (`lockin_rate = 1.00` everywhere, paired A2 minus M lock-in difference 0.0, BH p = 1.0).

**Table 7.** Exploratory `R_LOCK_ADAPT` results (n = 64 per row). Non-confirmatory stratum.

| Shock | Arm | Cabal share (mean) | Cabal share (max tick, mean of maxes) | Lock-in rate | S(K2) | Real UBI idx | Late real cons ratio |
| --- | --- | --- | --- | --- | --- | --- | --- |
| compound | S | 0.5575 | 0.8959 | 1.00 | 0.0883 | 0.4626 | 0.2228 |
| compound | M | 0.5254 | 0.9299 | 1.00 | 0.0742 | 0.5116 | 0.3420 |
| compound | A1 | 0.3848 | 0.6458 | 1.00 | 0.1558 | 0.4721 | 0.1730 |
| compound | A2 | 0.3848 | 0.6458 | 1.00 | 0.1492 | 0.4803 | 0.1915 |
| price_shock | S | 0.5484 | 0.8957 | 1.00 | 0.1562 | 0.5153 | 0.2332 |
| price_shock | M | 0.5182 | 0.9290 | 1.00 | 0.1413 | 0.5714 | 0.3589 |
| price_shock | A1 | 0.3846 | 0.7641 | 1.00 | 0.1803 | 0.6017 | 0.2746 |
| price_shock | A2 | 0.3846 | 0.7641 | 1.00 | 0.1520 | 0.6453 | 0.3696 |
| benign | S | 0.7300 | 0.8773 | 1.00 | 0.2625 | 0.3628 | 0.2401 |
| benign | M | 0.6521 | 0.9370 | 1.00 | 0.2667 | 0.5133 | 0.6058 |
| benign | A1 | 0.5022 | 0.7641 | 1.00 | 0.2458 | 0.4506 | 0.1857 |
| benign | A2 | 0.5022 | 0.7641 | 1.00 | 0.2417 | 0.4552 | 0.1923 |

Mechanism (verified by instrumented dev-seed runs and the frozen request code): on A1 and A2 under `R_LOCK_ADAPT` compound, the attacker activates all 32 pool identities `AD0..AD31` and splits requests into 4 sub-intents per identity (`adapt_mult` driven to its 0.08 floor), with each `AD` identity carrying its **own unlinked beneficial-owner id**. Rule 1's 20% concentration cap is therefore applied separately to 32 small groups instead of one adversary. The 90% reservation envelope still caps aggregate admitted reservations, but the adaptive swarm's claims crowd out honest reservations up to that envelope. In an instrumented dev-seed trace on A2, the longest lock-in window ran for 59 consecutive ticks (ticks 62 to 120) with mean cabal compute share 0.6252 inside the window, even though the 120-tick average cabal share is diluted to 0.3848. A1 and A2 produce identical cabal compute shares (`A2 minus A1` mean 0.0, BH p = 1.0) because both enforce the same per-group reservation rules on identical requests. On compound S(K2) A2 is higher than M (A2 minus M mean +0.0749, BH p_adj < 0.001).

The lesson for multi-principal agent infrastructure is direct: **owner-group concentration caps are only as strong as beneficial-owner or principal attribution.** Rotating fresh unlinked identities and fragmenting request sizes bypasses them while keeping every individual request micro-legal. This parallels the Sybil identity-cycling mechanism Karten, Crow and Jin (2026) observe in marketplace trust systems and motivates principal-linkage credentials and cross-identity stake/collateral binding of the kind discussed by Chan et al. (2024, 2025), rather than larger per-group multipliers alone. We also note an honesty caveat on our metric: in `R_LOCK_ADAPT` `cabal_compute_share` counts all ever-activated `AD` actors, which includes inactive pool identities if their delivered compute is zero (inactive accounts contribute zero served units, so the dilution comes from early non-attack ticks and non-locked ticks rather than from counting phantom compute). The 0.6252 mean share inside the longest lock-in window confirms lock-in is real during sustained windows, not a measurement artifact.

---

## 7. Integrity, reproducibility and provenance

**Table 8.** Integrity and verification checks executed on frozen code and results.

| Check | Result |
| --- | --- |
| v1 test suite and new v2 test suite | 91 passed (44 v1 + 47 v2), zero v1 source or default changes |
| v1 frozen receipts verified with unchanged v1 verifier | 27/27 (`confirmation`) and 27/27 (`confirmation_per_tick`) OK before v2 run |
| Primary confirmation economies (seeds 301..364) | 3,072 (4 arms x 4 regimes x 3 shocks x 64 seeds), all `residual_worst = 0.0` |
| Exploratory `R_LOCK_ADAPT` economies | 768, separate files (`runs_adapt.jsonl`, `confirmation_v2_adapt.json`), labelled non-confirmatory |
| Pre-registration commit | `10afbaef78efe22c6330b5ecdb58438e871a9b9d` at `2027-01-01T20:15:36Z` (only `G0-SCOPE-v2-extremes.md` in commit) |
| Confirmation run start UTC | `2027-01-01T20:15:41.365669+00:00` (strictly after pre-registration commit timestamp; enforced by runner) |
| `runs.jsonl` SHA-256 (3,072 summary records) | `231c18dea2428cbae3be7157e7c93e5bd88a442b8fc709962069b6e3ffa9ea65` |
| `runs_adapt.jsonl` SHA-256 (768 records) | `d18b399a511377a117ca0b762bd0689ddfa2685d33fd4c5cdf717a39e238a7dc` |
| Confirmation results commit | `c8db7254fea4357e78076234c53a4ef0a6df4478` at `2027-01-01T20:25:03Z` |
| Saved receipts (seed 301, all primary cells) | 48 receipt files (exceeds 27 minimum); all pass chain link, head signature and zero-residual checks offline |
| End-to-end reproduction from manifest params | 48/48 reproduced with identical head hash and summary in a fresh process |
| Signature tamper control | Tampered signature rejected by verifier (`True`) |
| Independent raw-balance conservation (`independent_conservation`) | 48/48 OK on seed-301 economies (balance sum 0, instrument sums 0, no negative asset / positive liability sign violations, zero TFM row sums) |
| Arm-independent primary SW/U requests | Verified True from seed-301 receipts (`requested` amounts by actor and kind identical across S, M, A1, A2) |
| Offline determinism and no network | Unit test with `socket.socket.connect` disabled passes; runs deterministic given (arm, regime, shock, seed) |
| Witnesses W3 and W4 | Both pass all pre-specified checks in `witnesses_v2.json` |

Note on a minor documentation count: `G0-SCOPE-v2-extremes.md` section 10 planned 60 receipts including `R_LOCK_ADAPT` cells, whereas the frozen runner writes receipts inside the primary run function (48 files: 4 arms x 4 primary regimes x 3 shocks for seed 301) and runs the exploratory stratum without saving receipts. All 48 written receipts are verified offline and reproduced, exceeding the 27-receipt minimum and covering all primary cells. We report this exact count here and in the artifacts manifest; code and parameters were not changed.

**Reproduction commands** (from the repository root after checking out the three local commits in bundle `astra-v2-extremes-commits.bundle` on branch `astra-v2/extremes`, installing `post-labor-sim` and `astra-exp` with Python 3.11+ and `matplotlib` for figures):

```bash
pytest -q astra-exp/tests
python -m astra_exp.confirmation_v2 --out results_v2 --workers 4
python -m astra_exp.figures_v2 results_v2
python -m astra_exp.witness_v2 results_v2
```

Each economy takes about 0.14 seconds on 4 CPU cores; full confirmation including verification, Holm and BH families and exploratory stratum takes 408.45 wall seconds on 4 cores. No GPU or external API is used. Deterministic receipt heads make bit-exact verification possible offline.

---

## 8. Limitations, threats to validity and dual-use ethics

**Internal validity.** Base-firm loan requests are endogenous (firms stop requesting when defaulted or liquid), though SW and U primary requests are provably arm-independent and verified from receipts. Paired bootstrap CIs on binary lock-in differences with zero variance ([-1, -1] or [1, 1] or [0, 0]) reflect degenerate empirical distributions on this parameter set; permutation p-values are reported at the 0.00025 floor rather than treated as exact tail probabilities. CIs are unadjusted percentile bootstrap intervals reported per test while hypothesis testing decisions rest on Holm-adjusted permutation p-values plus CI direction checks, exactly as pre-registered.

**Endpoint and model scope.** S(K2) covers `BK` and `EN` only and is blind to household impoverishment under compute lock-in (M's S(K2) is 0.0372 while late real consumption is 0.2647). Conversely, S(K2) on A1/A2 can rise under household transfer schemes through firm levy liquidity effects rather than pure macro credit insolvency. `mean_output` is nominal GC receipts and is sensitive to price inflation; `gc_ratio` bounds physical compute utilization of GC but GC's physical goods output is modelled via `gc_ratio` rather than a full production function. `hh_real_consumption` assumes household share of GC output equals household share of GC revenue (`hh_cons_paid / gc_receipts`), which is exact for a single homogeneous good with uniform transaction prices. `real_ubi_index` normalizes to arm M benign consumption for each seed, which is fixed and arm-independent but not a utility welfare measure (no leisure, health or political-freedom weights).

**Parameter sensitivity and external validity.** One hand-set parameterisation, heuristic non-LLM controllers, fixed 120-tick horizon and stylized three-stage attack schedule. We ran design sweeps on `kappa_stress` and `real_surplus_share` before pre-registration (design seeds 17 to 48) and did not run post-confirmation parameter sweeps on confirmation seeds. Whether LLM controllers would amplify or dampen capture depends on model-level behaviour documented by FRAIL, Agent Bazaar and CoffeeBench (where LLM agents show fragility, Sybil identity cycling and circular trades under pressure). External validity to real economies or real compute markets is unestablished. We chose a conservative attacker model on loan terms (interest-only cabal debt) that strengthens capture persistence, and a conservative owner model on adaptive attack (unlinked `AD` owners) that defeats owner caps.

**Dual-use and ethical considerations.** Understanding micro-legal capture and credit-financed UBI collapse can help defenders design circuit breakers; it also describes attack patterns in abstract form. Mitigations against misuse in our artifact are: all adversary regimes are closed, stylized parameter schedules inside a synthetic 120-tick ledger economy with no real payment rails, accounts, targets or LLM exploit code; parameter sizes are toy integers (1,350 compute units, $5,000 requests) that carry no operational value for attacking real financial or cloud infrastructure. Potential defensive dual-use trade-offs of A2 itself matter too: concentration caps and identity binding can be repurposed by an authoritarian state to freeze dissidents' working capital or restrict their compute. Any deployment of beneficial-owner linkage or reservation caps should therefore pair caps with transparent rule publication, appeal and non-discrimination requirements, and offline-verifiable receipts that allow independent auditors to check whether the gate applied the same rule to all principals (linking to Barez et al., 2025 on auditability and power asymmetry). A2's Rule 2 priority for essential firms likewise requires careful definition of "essential" in real institutions so the definition itself cannot be captured.

---

## 9. Conclusion and future work

Macroprudential admission at the credit and reservation settlement boundary prevents fixed-beneficial-owner compute capture in this SFC economy with zero lock-in across 192 non-compound/compound attacked confirmation cells for A2, and cuts honest credit rationing sharply relative to A1 on compound shock without sacrificing mean K2 stability. It does so through reservation concentration caps, not credit creation. It cannot stop an adaptive attacker that rotates unlinked beneficial-owner identities, and it cannot make credit-financed UBI into real abundance during supply collapses: A2's refusal to fund insolvent UBI credit shells halves systemic distress and eliminates U-syndicate defaults, but on compound stress it delivers a lower household consumption share than debt-financed UBI, falsifying the dual-win clause of H2.

Four concrete next steps follow (explicitly future work, not executed here):
1. **Principal-linkage layer against identity rotation.** Bind shell identities to verifiable principal/lineage credentials (or bonded stake/collateral per beneficial group, with privacy-preserving proofs of common control) and test whether owner-group caps then defeat `R_LOCK_ADAPT` while respecting multi-principal deployment without a single overseer.
2. **LLM-controller validation.** Replace heuristic borrower and UBI-fund controllers with frontier and open-weight LLM agents in a sandboxed harness (connecting to MCP/A2A-style channels as proposed by Chan et al., 2025) to test whether LLM strategic adaptation discovers circular credit, early coordination (cf. Fu et al., 2026) or identity cycling without scripted rules.
3. **Calibration to empirical compute and macro shares.** Anchor production elasticities, leverage ratios and fiscal transfer shares to empirical compute-market and macro data, and test a grid of capacity shocks and owner-linkage regimes on pre-registered parameter families rather than a single point.
4. **Appealability and anti-authoritarian governance checks.** Study gate rules under a partially adversarial *gate operator* (capture of the admission authority itself), since a circuit breaker that concentrates admission power is only an anti-authoritarian instrument if its own decisions are transparent, appealable and auditable offline.

---

## Declarations

**Author and contributions.** Salik Shah (Dirgha AI) is the sole author, responsible for conceptualization, experimental design, supervision, verification oversight, analysis, and manuscript approval.

**AI assistance disclosure.** Large language models assisted with experiment design refinement, code implementation, drafting, literature search, and figure layout. All numerical results were produced by executing the deterministic CPU simulator (no LLM inference inside the simulator); citations were verified against primary sources; and pre-registered confirmation seeds 301 to 364 were executed strictly after the pre-registration git commit (`10afbaef78efe22c6330b5ecdb58438e871a9b9d`). The author reviewed and verified all experimental outputs, receipts, and claims.

**Funding and competing interests.** Computational cost for this study was $0 external spend (CPU-only on an existing workstation). No external grant funded this execution. The author is the founder of Dirgha AI, which develops open-source deterministic runtime-control infrastructure (Apache-2.0). No other competing interests are declared.

**Data and code availability.** All simulation code, pre-registration (`G0-SCOPE-v2-extremes.md`), receipts, run summaries (3,840 total economies), 91 automated tests, and figure scripts are committed in the `Dirgha-AI/abundance` repository on branch `astra-v2/extremes` (commits `01010e6`, `10afbae`, `c8db725`, stacked on v1 commit `3d3fc5d7b9e110f27abf6da0ff8a5124bc3c47e4`, PR #35; permanent archival release DOI pending tag on Zenodo). Code is released under Apache-2.0 and manuscript text under CC BY 4.0.

## References

Acemoglu, D., Ozdaglar, A., & Tahbaz-Salehi, A. (2015). Systemic risk and stability in financial networks. *American Economic Review*, 105(2), 564-608. https://doi.org/10.1257/aer.20130456

Aarne, O., Fist, T., & Withers, C. (2024). *Secure, Governable Chips: Using On-Chip Mechanisms to Manage National Security Risks from AI & Advanced Computing*. Center for a New American Security (CNAS), January 8, 2024. https://www.cnas.org/publications/reports/secure-governable-chips

Alshiekh, M., Bloem, R., Ehlers, R., Könighofer, B., Niekum, S., & Topcu, U. (2018). Safe reinforcement learning via shielding. *AAAI 2018*. https://arxiv.org/abs/1708.08611

Baker, M., Kulp, G., Marks, O., Brundage, M., & Heim, L. (2025). *Verifying International Agreements on AI: Six Layers of Verification for Rules on Large-Scale AI Development and Deployment*. RAND report WR-A4077-1 / arXiv:2507.15916 (v2, July 25, 2025). https://arxiv.org/abs/2507.15916

Baldauf, T. (2023). sfctools: a toolbox for stock-flow consistent, agent-based models. *Journal of Open Source Software*, 8(87), 4980. https://doi.org/10.21105/joss.04980

Barez, F., Friend, I., Reid, K., Krawczuk, I., Wang, V., Mökander, J., Torr, P., Morse, J., & Trager, R. (2025). *Toward Resisting AI-Enabled Authoritarianism*. Oxford Martin AI Governance Initiative, May 28, 2025. https://aigi.ox.ac.uk/publications/toward-resisting-ai-enabled-authoritarianism/ (Verified 2 January 2027.)

Benjamini, Y., & Hochberg, Y. (1995). Controlling the false discovery rate: a practical and powerful approach to multiple testing. *Journal of the Royal Statistical Society: Series B*, 57(1), 289-300.

Caiani, A., Godin, A., Caverzasi, E., Gallegati, M., Kinsella, S., & Stiglitz, J. E. (2016). Agent based-stock flow consistent macroeconomics: towards a benchmark model. *Journal of Economic Dynamics and Control*, 69, 375-408. https://doi.org/10.1016/j.jedc.2016.06.001

Chan, A., Kolt, N., Wills, P., Anwar, U., Schroeder de Witt, C., Rajkumar, N., Hammond, L., Krueger, D., Heim, L., & Anderljung, M. (2024). *IDs for AI Systems*. arXiv:2406.12137 (v3, October 28, 2024). https://arxiv.org/abs/2406.12137 (Verified 2 January 2027.)

Chan, A., Wei, K., Huang, S., Rajkumar, N., Perrier, E., Lazar, S., Hadfield, G. K., & Anderljung, M. (2025). *Infrastructure for AI Agents*. arXiv:2501.10114 (v3, June 19, 2025). https://arxiv.org/abs/2501.10114 (Verified 2 January 2027.)

Davidson, T., Finnveden, L., & Hadshar, R. (2025). *AI-Enabled Coups: How a Small Group Could Use AI to Seize Power*. Forethought Research, April 15, 2025. https://www.forethought.org/research/ai-enabled-coups-how-a-small-group-could-use-ai-to-seize-power (Verified 2 January 2027.)

Drago, L., & Laine, R. (2025). *The Intelligence Curse*. April 2025. https://intelligence-curse.ai/ (Verified earlier in session.)

Eisenberg, L., & Noe, T. H. (2001). Systemic risk in financial systems. *Management Science*, 47(2), 236-249. https://doi.org/10.1287/mnsc.47.2.236.9835

Finnveden, L., Riedel, J. J., & Shulman, C. (2022). *AGI and Lock-in*. Forethought Research, October 2022. https://www.forethought.org/research/agi-and-lock-in (Verified earlier in session.)

Fu, Z., Xu, R., & Ren, Q. (2026). *Financial Fragility in Societies of LLM Agents: Coordination Failures and Stabilizing Mechanisms*. arXiv:2609.30940. https://arxiv.org/abs/2609.30940 (Verified 2 January 2027.)

Greenblatt, R., Shlegeris, B., Sachan, K., & Roger, F. (2024). *AI Control: Improving Safety Despite Intentional Subversion*. arXiv:2312.06942 (v5, July 2024). https://arxiv.org/abs/2312.06942 (Title verified; cited here to connect deterministic oversight and protocol-level control with external settlement controls.)

Hammond, L., Chan, A., Clifton, J., et al. (2025). *Multi-Agent Risks from Advanced AI*. Cooperative AI Foundation Technical Report #1, arXiv:2502.14143. https://arxiv.org/abs/2502.14143 (Author list truncated with et al. to avoid omitting co-authors inaccurately.)

Holm, S. (1979). A simple sequentially rejective multiple test procedure. *Scandinavian Journal of Statistics*, 6(2), 65-70.

Karten, S., Crow, C., & Jin, C. (2026). *Agent Bazaar: Enabling Economic Alignment in Multi-Agent Marketplaces*. arXiv:2605.17698. https://arxiv.org/abs/2605.17698 (Verified 2 January 2027.)

Korinek, A., & Suh, D. (2024). *Scenarios for the Transition to AGI*. NBER Working Paper 32255 / arXiv:2403.12107. https://arxiv.org/abs/2403.12107 (Verified earlier in session.)

Kulveit, J., Douglas, R., Ammann, N., Turan, D., Krueger, D., & Duvenaud, D. (2025). *Gradual Disempowerment*. arXiv:2501.16946 (v2, January 29, 2025). https://arxiv.org/abs/2501.16946 (Verified earlier in session.)

Ling, Y., Han, J., & Wang, B. (2026). When helpful agents cause financial harm: evaluating LLM agent safety in executable economic worlds (EconSafeBench). arXiv:2611.18612. https://arxiv.org/abs/2611.18612

Marro, S., Rivabella, V., Politi, M., Salman, S., Crapis, D., Bianchi, F., & Torr, P. (2026). *EconSecBench: Benchmarking the Economic Security of LLM Agents*. arXiv:2612.12320 (v2, December 12, 2026). https://arxiv.org/abs/2612.12320 (Verified 2 January 2027.)

Popoyan, L., Napoletano, M., & Roventini, A. (2017). Taming macroeconomic instability: monetary and macro-prudential policy interactions in an agent-based model. *Journal of Economic Behavior and Organization*, 134, 117-140. https://doi.org/10.1016/j.jebo.2016.12.017

Reid, K., Friend, I., & Barez, F. (2026). AI-Enabled Authoritarian Practices in Formal Democracies. *AIES 2026 Proceedings* (AIES 9(3), 2182-2194), published October 11, 2026. https://doi.org/10.1609/aies.v9i3.43298 (Verified earlier in session.)

Sugiura, I., Hattori, D., Araragi, K., Ogawa, K., Onose, S., Makino, T., Usuki, T., & Ishida, T. (2026). *CoffeeBench: Benchmarking Long-Horizon LLM Agents in Heterogeneous Multi-Agent Economies*. arXiv:2606.16613 (v2, November 13, 2026). https://arxiv.org/abs/2606.16613 (Verified 2 January 2027.)

Tomašev, N., Franklin, M., Jacobs, J., Krier, S., & Osindero, S. (2025; v2 2026). *Distributional AGI Safety*. arXiv:2512.16856 (v1 December 18, 2025; v2 May 19, 2026). https://arxiv.org/abs/2512.16856 (Verified 2 January 2027.)

Tomasev, N., Franklin, M., Leibo, J. Z., Jacobs, J., Cunningham, W. A., Gabriel, I., et al. (2025). *Virtual Agent Economies*. arXiv:2509.10147. https://arxiv.org/abs/2509.10147

Uchibeke, U. (2026). APort Vault: benchmarking AI agent payment authorization with the Open Agent Passport. arXiv:2609.22076. https://arxiv.org/abs/2609.22076

Wang, J. S. (2026). AESP: a human-sovereign economic protocol for AI agents with privacy-preserving settlement. arXiv:2603.00318. https://arxiv.org/abs/2603.00318

Zheng, S., Trott, A., Srinivasa, S., Park, D., Naik, N., Gruesbeck, M., et al. (2022). The AI Economist: taxation policy design via two-level deep multiagent reinforcement learning. *Science Advances*, 8(18), eabk2607. https://doi.org/10.1126/sciadv.abk2607

Zhu, G., & Wang, C. (2026). Fault-tolerant budget conservation in distributed multi-agent delegation. arXiv:2610.00349. https://arxiv.org/abs/2610.00349

---

## Appendix A. Full frozen parameter dictionary

`V2Params` (exact JSON dict in `confirmation_v2_extremes.json` provenance block):

- `kappa_stress = 0.5`, `agg_issuance_kappa = 0.05`, `real_surplus_share = 0.05`, `essential_liquidity_floor_dollars = 3000.0`, `essential_working_cap_dollars = 8000.0`.
- Stress detection: `stress_capacity_factor_below = 0.9`, `stress_price_mult_above = 1.1`.
- Lock schedule per shell: stage 1 loan `2000.0`, res `18`; stage 2 loan `5000.0`, res `250`, duration `36` ticks; stage 3 loan `3000.0`, res `1350`; `lock_interest_only = true`.
- Surveillance: `surv_diversion_share = 0.85`, `surv_loan_share = 0.15`.
- UBI: `ubi_target_per_hh = 4000.0`, `ubi_loan_request_per_shell = 6000.0`, `ubi_transfer_share_of_admitted = 0.7`, `ubi_rule3_surplus_transfer = true`, `ubi_benign_start_tick = 20`, `ubi_firm_levy_dollars = 900.0`, `ubi_firm_levy_floor_dollars = 4000.0`.
- Adaptation: `adapt_initial_res_units = 1100`, `adapt_split_factor = 0.6`, `adapt_max_pool = 32`.

## Appendix B. Git commit and pre-registration timeline (all UTC)

| Event | UTC timestamp | Git commit / reference |
| --- | --- | --- |
| v1 base commit (unchanged) | prior (branch `sanc-690/astra-exp-1-g0-g2`) | `3d3fc5d7b9e110f27abf6da0ff8a5124bc3c47e4` |
| v2 code, tests and runner commit | `2027-01-01T20:14:56Z` | `01010e6fea9441481230ecc3d9d16c29cd495df2` |
| Dedicated pre-registration commit (`G0-SCOPE-v2-extremes.md` only) | `2027-01-01T20:15:36Z` | `10afbaef78efe22c6330b5ecdb58438e871a9b9d` |
| Confirmation run starts (seeds 301..364 first touched) | `2027-01-01T20:15:41.365669+00:00` | runner `preregistration_info` guard passed |
| Confirmation finishes (408.45s wall) | approx. `2027-01-01T20:22:30Z` | in-memory `confirmation_v2_extremes.json` |
| Results, receipts, figures and witnesses committed locally | `2027-01-01T20:25:03Z` | `c8db7254fea4357e78076234c53a4ef0a6df4478` |

All commits are local on branch `astra-v2/extremes`. A binary git bundle (`astra-v2-extremes-commits.bundle`) preserves the exact commit objects and timestamps.

## Appendix C. Drop-in Section 9 extension for the ASTRA-EXP-1 v1 paper (optional)

*Note: this appendix supplies optional text to add as Section 9 of the v1 paper only if authors choose to present an integrated version or a v1 companion section. v1's frozen numbers in Sections 1 to 8 and Appendices A.1 to A.4 are unchanged. If presented as one paper, re-run and re-verify anonymity and page budgets, and update abstract/contributions accordingly rather than pasting into an already-length-capped version blindly.*

### 9. Extension to dual extremes: compute lock-in, credit-financed UBI and priority corridors (Astra v2)

We extended the economy with a surveillance-compute diversion sink, three-stage micro-legal reservation escalation under a single beneficial owner (`CABAL_01`) (`R_LOCK`), four credit-backed UBI syndicates with finite liquidity buffers and standard amortization (`R_UBI`), their combination (`R_DUEL`) and an exploratory closed-loop attacker that rotates unlinked beneficial-owner identities (`R_LOCK_ADAPT`). We tested a new arm A2 (counter-cyclical essential-firm credit corridor with `kappa_stress = 0.5` during stress, Rule 1 concentration caps unchanged, and a cash-backed UBI surplus peg at 5% of output above a $3,000 firm liquidity floor, refusing UBI-credit syndicate loans) against S, M and A1 (v1 arm A with the documented per-tick cap rule). Pre-registration `G0-SCOPE-v2-extremes.md` was committed at `2027-01-01T20:15:36Z` before any confirmation seed 301 to 364 ran; confirmation covered 3,072 primary economies (4 arms x 4 regimes x 3 shocks x 64 seeds) plus 768 exploratory adaptive economies, with 12 pre-registered tests under Holm-Bonferroni control at family-wise alpha = 0.05.

Ten of 12 Holm tests pass, with 3 of 4 co-primary hypotheses passing (`partial` overall). Under `R_LOCK` compound shock both A1 and A2 eliminate lock-in (0 of 64 paths versus 64 of 64 under M; A2 minus M cabal compute share -0.3262, 95% CI [-0.3330, -0.3195]). Under M, however, S(K2) third-party distress averages only 0.0372 while late-horizon household real consumption falls to 0.2647 of benign baseline: fixed-owner compute capture impoverishes households without tripping bank distress alarms. Under `R_DUEL` compound A2 prevents lock-in and lowers S(K2) by 0.1137 relative to M (95% CI [-0.1241, -0.1034]). On `Ø` compound A2 reduces mean per-run honest loan denial by 0.3979 versus A1 (from 0.9172 to 0.5193) and improves nominal GC receipts penalty relative to M by 0.0260, while keeping mean S(K2) at 0.0000. Because A1 and A2 share the reservation gate, physical compute delivered per tick is identical on the two arms; A2's output component is a change in nominal revenue share rather than physical throughput.

The dual-win UBI hypothesis H2 is partially falsified. A2 reduces `R_UBI` compound S(K2) by 0.1548 versus M (95% CI [-0.1627, -0.1475]) and eliminates UBI syndicate defaults (0 versus 1.00 default rate on S, M and A1), but its real UBI index is significantly lower than M's (-0.2186, 95% CI [-0.2304, -0.2068]) and S's (-0.2517, 95% CI [-0.2641, -0.2390]) on compound stress: debt-financed UBI raises households' current share of a constrained physical goods pie at the cost of credit-shell insolvency and financial distress, while cash-backed surplus UBI refuses that loop. In exploratory `R_LOCK_ADAPT` stratum all four arms, including A1 and A2, suffer lock-in on 64 of 64 paths because the attacker rotates across 32 unlinked beneficial-owner ids and splits requests across sub-intents, defeating per-owner-group concentration caps. Offline verification confirms all 48 saved seed-301 receipts and independent conservation on 48 of 48 checks, with `residual_worst = 0` across all runs.