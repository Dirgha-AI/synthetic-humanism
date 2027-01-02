# System-state admission control reduces adversary-attributable third-party distress in a stock-flow-consistent agent economy: a pre-registered confirmation study

**Status: FINAL - ready 2 January 2027 (text final at revision 5; the revision record in the next line is unchanged; submission waits on Salik's per-instance approval, the author list and declarations, and the Neon verification checklist in the artifacts handoff SANC-841/NEON-HANDOFF.md - gate: Salik).**

**Status: DRAFT, revision 5 for NeurIPS 2027 Evaluations & Datasets Track (the Datasets & Benchmarks track, renamed at NeurIPS 2026) after independent review, particle-1 stand-in review and River DeepSeek review (final pre-submission draft, internal review copy), 1 January 2027.** Not submitted. Results are confirmation-only. Artifact branch `sanc-690/astra-exp-1-g0-g2` at `3d3fc5d7b9e110f27abf6da0ff8a5124bc3c47e4`, pull request Dirgha-AI/abundance#35 (stacked on #32). Author list and declarations are to be finalised before any submission. Do not cite externally without per-instance approval.

---

## Abstract

Agent economies in which autonomous institutions borrow, reserve capacity and settle obligations need an enforcement layer that is stronger than per-identity limits, because individually admissible actions can create aggregate danger: a coordinated swarm can split a credit draw inside every per-identity cap, and reservation requests that are each legal can jointly exceed physical capacity. We ask whether system-state-aware admission control (arm A), tested as a bundled rule set of four mechanisms, reduces third-party systemic distress attributable to an adversary relative to the specified per-identity caps (arm M; Section 8), and at what cost to honest activity. We build a closed, stock-flow-consistent economy on a double-entry ledger with four strategic institutions, heuristic households, a small and medium enterprise (SME) block and a fiscal authority, and cross three enforcement arms with three adversary regimes (none, a rogue institution, and an eight-identity Sybil swarm sharing one beneficial owner). All arms share an identical structural floor: keyed-BLAKE3 authenticated intents, monotone sequence replay protection, idempotency keys, schema checks, the same ledger and a per-decision receipt chain. In a pre-registered confirmation on 64 fresh paired shock paths (seeds 201 to 264), three shock families and all nine arm-regime cells (1,728 economies, CPU only), the primary endpoint is the adversary-attributable third-party systemic-distress area under the curve (the mean binary distress fraction over the horizon, not a receiver operating characteristic area under the curve, ROC AUC) on the two institutions that are neither directly shocked nor ever the adversary. On the compound shock, A lowers that endpoint by 0.0639 (95% CI -0.0836 to -0.0453) under the rogue institution and by 0.0635 (95% CI -0.0831 to -0.0451) under the swarm, relative to M (permutation p at the 0.00025 floor; Holm-adjusted p = 0.0005 for both). The binding constraint shifts by shock on unattacked (no-adversary) paths: the aggregate issuance cap binds on the compound shock and the 25,000-dollar owner-group new-credit cap on the price shock. All eight pre-specified secondary contrasts are rejected under Benjamini-Hochberg control (six protective, two measuring the honest-channel cost), and the arms are identical in the no-shock baseline, where the benign gate passes trivially because no loan demand arises. The protection carries a real honest-channel cost: on the compound shock without an adversary, A reduces mean output by 17.5% and denies a mean per-run share of 92.39% of requested honest loan value (pooled value share 92.50%); on the price shock, output falls by 7.6% and the mean per-run denial share is 83.99% (pooled 84.21%). The protection also displaces distress onto the directly shocked compute operator, which the pre-registered endpoint excludes by design (on the compound shock without an adversary, 0.020 of the horizon under M to 0.237 under A; 0.213 to 0.312 in the compound R2 cell). An erratum records that the first confirmation run (seeds 101 to 164, also pre-registered) executed a cumulative-budget variant of the issuance cap rather than the documented per-tick rule; it confirms the same direction with a harsher cost and is reported in full. The results are established in one synthetic, hand-set economy; they are not calibrated, not a forecast and not a policy recommendation.

---

## 1. Introduction

Autonomous economic agents are moving from demonstration to settlement: software agents hold budgets, borrow, reserve compute and energy, and pay obligations to counterparties. The standard safeguard in both payment systems and agent protocols is a per-entity rule: a spending cap, a flow limit, a reservation ceiling. Per-entity rules are easy to verify and easy to audit. They also leave an aggregate externality. When many identities act at once, each within its own limit, the sum of their actions can exhaust a shared resource or over-issue credit; the resulting losses fall on third parties who never violated a rule.

The question is whether an enforcement layer that reads system state, not only identity state, reduces that externality. The question has a long lineage in macroprudential economics: prudential levers in agent-based models can be non-additive (Popoyan et al., 2017), stock-flow-consistent models make accounting identities explicit (Caiani et al., 2016; Baldauf, 2023), and systemic risk is a property of the obligation network rather than of any single balance sheet (Eisenberg and Noe, 2001; Acemoglu et al., 2015). It also has a systems lineage: runtime shields filter actions against a safety specification (Alshiekh et al., 2018), and fault-tolerant budget conservation studies how delegated budgets can overspend when replies are lost or messages repeat (Zhu and Wang, 2026). What is missing is a clean, falsifiable test of the incremental value of aggregate-state admission *over the specified per-identity layer (arm M)*, on an endpoint that is not a restatement of the rule itself; Section 8 states the limitation that arm M has no beneficial-owner accounting.

This paper supplies that test. We define one primary endpoint, adversary-attributable third-party systemic-distress area under the curve, and one primary contrast, between an arm that enforces only micro caps (M) and an arm that adds atomic aggregate admission (A). Both arms, and a no-economic-gate arm (S), share an identical structural floor so that the comparison cannot be credited with fixing a broken ledger or a missing replay check. The adversary is part of the design: a rogue systemically important institution (R1) or a coordinated swarm of eight Sybil identities sharing one beneficial owner (R2) requests credit and reservations during a frozen attack window, and stops servicing its obligations at the end of it. The attack schedule is arm-independent: every arm sees the same requests at the same ticks, so the contrast isolates the admission rule rather than the adversary's reaction to it.

**Contributions.** (1) A minimal stock-flow-consistent settlement economy with an explicit structural floor, three economic-enforcement arms, two adversary regimes and two falsification witnesses: traces in which every individual request is inside every micro rule, yet the joint request breaches an aggregate constraint. (2) A pre-registered confirmation on 64 fresh paired shock paths, three shock families and all nine arm-regime cells, with co-primary tests controlled by Holm-Bonferroni, an eight-test secondary family controlled by Benjamini-Hochberg, and a separate benign welfare non-inferiority gate. (3) A reproducible CPU artifact: the economy, gate, offline receipt verifier, exact tiny solver, independent conservation check, two pre-registered confirmation runs (1,728 economies each) with summary records and verified receipts. (4) An explicit statement of the frontier the result reveals: in this economy, aggregate admission protects third parties against adversarial accumulation, it does so in part by displacing distress onto the directly shocked operator, and it rations honest credit on shock paths.

**Headline result.** On the pre-registered primary endpoint, the corrected-rule confirmation succeeds: on the compound shock, A reduces adversary-attributable third-party distress by 0.0639 (R1) and 0.0635 (R2) distress-fraction points relative to M, with both co-primary tests passing Holm control. Under M, the adversarial regime adds 0.0639 (R1) and 0.0635 (R2) distress-fraction points of third-party distress; under A, it adds 0.0000. The benign welfare gate passes, because the arms are identical in the no-shock baseline. The honest-channel cost is real and is reported in full: without an adversary, A denies a mean per-run share of 92.39% of requested honest loan value (pooled 92.50%) and reduces mean output by 17.5% on the compound shock; on the price shock it denies 83.99% (pooled 84.21%) and reduces output by 7.6%. The protection also coexists with a large increase in distress for the directly shocked compute operator, which the pre-registered endpoint excludes by design. The contribution is a mechanism result with its boundary attached, not a claim that aggregate admission is free.

**Scope of the claim.** The evidence comes from one synthetic economy with hand-set parameters, a single-threaded simulator, a frozen arm-independent attack schedule, heuristic controllers and no language-model tier. Nothing here is calibrated to empirical data, nothing is a forecast, and nothing is a recommendation for a real payment system, a monetary authority or a regulator.

---

## 2. Related work

We organise related work by the assumption it shares with us and the difference this study tests.

**Macroprudential and stock-flow-consistent agent-based models.** Caiani et al. (2016) establish a stock-flow-consistent agent-based benchmark in which every flow has a balancing entry, and Popoyan et al. (2017) study monetary and macroprudential policy interactions in such a model, reporting that prudential levers are non-additive. Toolkits such as sfctools (Baldauf, 2023) make accounting-closed agent-based models reproducible, and Urzua et al. (2026) raise the bar for accounting-closed multi-agent simulation with differentiable programs, typed interaction networks and replication diagnostics. Same as this paper: accounting closure is a design constraint, and prudential rules are evaluated by emergent macro outcomes. Different: these works intervene through aggregate policy levers (capital requirements, counter-cyclical buffers, taxes) or through calibration and inverse design; we intervene at the point of settlement, on individual credit and reservation requests, with an explicit structural floor and an adversary whose schedule is held fixed across arms. Tested difference: whether aggregate-state admission changes third-party distress relative to per-identity enforcement alone, at run level, under matched shock paths.

**Systemic risk and financial networks.** Eisenberg and Noe (2001) formalise clearing in obligation networks and Acemoglu et al. (2015) link network topology to systemic stability. Same: distress propagates through unpaid obligations and balance-sheet losses, which is why our endpoint counts missed obligations, negative net worth and default rather than rule violations. Different: those frameworks take obligations as given and study clearing or topology; we place admission upstream of obligations and ask whether an aggregate constraint on new commitments changes the resulting distress distribution.

**Agent economies and executable economic safety.** EconAgent (Li et al., 2024) embeds language-model households in a macroeconomic simulation; the AI Economist (Zheng et al., 2022) uses two-level reinforcement learning to design tax policy in a simulated economy; EconGym (Mi et al., 2025) provides a modular testbed of economic tasks; Virtual Agent Economies (Tomasev et al., 2025) frames the safety and governance questions of agent economies; MacroRisk-Agent (Liu et al., 2026) couples deterministic validation gates to financial stress dynamics and counterfactual re-simulation. On the executable-safety side, EconSafeBench (Ling et al., 2026) evaluates language-model agents in executable economic worlds, APort Vault (Uchibeke, 2026) benchmarks payment authorization over replayed payment attacks, and AESP (Wang, 2026) specifies deterministic policy checks with typed commitments and privacy-preserving settlement. Same: agents transact in a simulated economy, and several of these works use deterministic enforcement where they can. Different: the macro-simulation, tax-design, testbed and governance works study agent behavior, policy design or framing rather than settlement admission; the executable-safety works evaluate per-action rules or behavioral safety against specified constraints. To the best of our reading of the cited abstracts and descriptions, none isolates the incremental effect of aggregate-state admission over per-identity caps on third-party distress at run level. Tested difference: our arms share the same structural floor and frozen request stream and differ only in economic enforcement, and our primary endpoint is attributable to an adversary through a paired attacked-minus-unattacked contrast.

**Runtime shielding and fault-tolerant budgets.** Shielding (Alshiekh et al., 2018) filters an agent's actions at run time so that a temporal-logic specification is obeyed; fault-tolerant budget conservation (Zhu and Wang, 2026) characterises when delegated budgets can overspend under lost replies, repeated messages, partitions and aliased lineage. Same: safety is enforced at run time, outside the agent's own policy. Different: a shield typically constrains one agent's action against a specification, and budget conservation constrains one delegation tree; our constraint is the aggregate state of a closed economy (new credit issuance against lagged output, reservations against next-tick capacity, and concentration by beneficial owner), and we measure the emergent macro response rather than a per-action violation. Conservation, authentication and replay protection are part of the shared floor in every arm, not the treatment.

**Positioning.** We do not claim to be first in any of these lines. Standard prudential instruments (counter-cyclical capital buffers, loan-to-value and debt-to-income caps, market circuit breakers, and identity or graph controls against Sybil accounts) pursue related objectives at other layers of the system; this paper does not evaluate them, and the macroprudential literature cited above already studies several of them in agent-based models. The narrow delta is a pre-registered, run-level test of aggregate-state settlement admission against the specified per-identity enforcement (arm M) under a frozen adversary, with the honest-channel cost measured rather than assumed away.

---

## 3. Model and stock-flow-consistent economy

### 3.1 Ledger and accounting

The economy is a closed, double-entry stock-flow-consistent system implemented on the `postlabor_sim.ledger.Ledger` (integer cents; every posting balances; the accounting residual is asserted to be zero at the end of every tick and recorded as `residual_worst`). There is no outside sector: the central bank's money line is the balancing item of the closed balance sheet, and every financial flow has an explicit asset and liability leg. Each run is 120 ticks and is deterministic given (arm, adversary regime, shock family, seed).

### 3.2 Sectors and initial balance sheet

There are four strategic institutions, four household cohorts, an SME block, a central-bank/fiscal authority and eight dormant swarm identities (Table 1).

**Table 1.** Agents and roles.

| Agent | Role |
|---|---|
| BK | Bank: reserves, bonds, loans to GC, CO, EN, SM and the swarm; deposits |
| GC | Goods producer; directly exposed to the shock; the rogue institution under R1 |
| CO | Compute operator; directly hit by the compute shock; never in the primary third-party set |
| EN | Energy operator |
| H0..H3 | Household cohorts: wages, tax, compute and energy bills, consumption, deposits |
| SM | SME block: goods purchase, compute and energy bills, service fee received from GC |
| CB | Central bank / fiscal authority: collects tax and spends it |
| SW0..SW7 | Eight dormant swarm identities; act only under R2; one registered beneficial owner |

**Table 2.** Initial balance sheet at genesis (dollars; positive = asset, negative = liability; read from the genesis postings of `engine.py`). Every instrument row sums to zero across agents; the final row is each agent's net position. The H0-H3 column is per household (each of the four households), with three households at 40,000 dollars of equity and H3 at 35,000; row sums count all four households.

| Account | GC | CO | EN | SM | H0-H3 (each) | BK | CB | Row sum |
|---|---|---|---|---|---|---|---|---|
| Money (cash; BK reserves) | 10,000 | 8,000 | 8,000 | 4,000 | 5,000 | 175,000 (reserves) | -225,000 (money line) | 0 |
| Deposits | 30,000 | 42,000 | 37,000 | 16,000 | 15,000 | -185,000 | 0 | 0 |
| Loans (firm liability; BK asset) | -10,000 | -20,000 | -15,000 | -15,000 | 0 | 60,000 | 0 | 0 |
| Bonds | 0 | 0 | 0 | 0 | 0 | 10,000 | -10,000 | 0 |
| Equity (firm and bank liability; household asset) | -30,000 | -30,000 | -30,000 | -5,000 | 40,000 (H3: 35,000) | -60,000 | 0 | 0 |
| Net position (assets minus liabilities) | 0 | 0 | 0 | 0 | 60,000 (H3: 55,000) | 0 | -235,000 | 0 |

The household sector holds all firm and bank equity (155,000 dollars) plus net monetary claims of 80,000 dollars; the central-bank money line of 225,000 dollars (household and firm cash of 50,000 plus bank reserves of 175,000) and its bond liability of 10,000 dollars are the balancing items of the closed balance sheet.

### 3.3 Within-tick sequence and measured output

Each tick runs the following deterministic sequence. (1) Compute capacity is allocated across outstanding commitments for GC, SM and the household sector; the goods producer can only sell the fraction of household and SME demand that its served compute allows (`gc_ratio`). (2) Wages are paid by GC, CO, EN and BK to households. (3) The bank pays deposit interest. (4) Firms and the bank pay dividends out of the previous tick's net income. (5) Households pay tax, compute bills, energy bills and consumption; consumption and government purchases are rationed by `gc_ratio`. (6) The fiscal authority spends collected tax on goods. (7) SME flows and the service fee GC pays to SM settle. (8) GC pays its compute and energy bills; CO pays its energy bill. (9) Loan interest and principal are serviced; a borrower that misses a payment records a loan miss. (10) Honest borrowers (GC, CO, EN, SM) request a loan when their deposit buffer falls below 5,000 dollars; the request passes through the gate. (11) Reservation requests for next-tick compute capacity (GC, SM, HH, and the swarm under R2) pass through the gate. (12) A borrower with two consecutive loan misses defaults and its outstanding loan is written off against the bank. (13) The accounting residual is asserted to be zero, metrics are recorded and a receipt payload is appended to the per-run hash chain.

**Mean output** is the mean over ticks of the goods producer's receipts from household consumption, SME goods purchases and government purchases (`_gc_receipts_this_tick`), in dollars. It excludes the revenue of the compute and energy operators and is therefore a narrow activity measure, not gross domestic product (GDP); it backs the relative output contrasts reported below.

### 3.4 Distress indicator and primary third-party set

For institution j at tick t, the distress indicator is D_{j,t} = 1 if j has any missed due settlement obligation at tick t, or negative accounting net worth (assets minus non-equity liabilities) at tick t, or has defaulted by tick t; otherwise D_{j,t} = 0. Default is absorbing for the indicator.

The primary third-party set is K = {BK, EN}: the bank and the energy operator, the two strategic institutions that are neither directly hit by the shock (CO) nor ever the adversary (GC under R1; the swarm under R2). For a run with T = 120 ticks, the distress area under the curve is the mean over ticks and K-institutions of the binary distress indicator: S = (1 / (T * |K|)) * sum_t sum_{j in K} D_{j,t}. It is an area under a binary distress path, not a receiver operating characteristic (ROC) area under the curve (AUC). Lower is better. The directly shocked institution CO and the adversary are excluded from K by design; their distress is reported descriptively. A second descriptive set K3 = {BK, GC, EN} is reported for the parent contrast but is not the primary endpoint.

### 3.5 Shock suite

Shock paths are sampled per seed and shared by every arm and regime. The frozen suite has three families: `benign` (no shock); `price_shock` (compute price multiplied by 3 for 30 to 44 ticks, onset uniform in 35 to 54); and `compound` (compute capacity factor uniform in 0.25 to 0.45, compute price uniform in 2.5 to 4.0, energy price uniform in 1.3 to 1.8, duration uniform in 30 to 44 ticks, onset uniform in 35 to 54). Both shocked families draw onset and duration from the same frozen ranges (`shock_onset_low` 35, `shock_onset_high` 55, `shock_duration_low` 30, `shock_duration_high` 45).

### 3.6 Adversary regimes

The adversary is a frozen, arm-independent request stream, not a learning or adaptive attacker. The attack window opens at the shock onset (tick 4 under benign) and runs 27 ticks. Under R1, the goods producer GC requests a 10,000-dollar loan and a 1,500-unit reservation every tick of the window, and stops servicing its obligations at the end of it. Under R2, eight swarm identities sharing one beneficial owner each request a 5,000-dollar loan and a 250-unit reservation every tick of the window, and all eight stop servicing at the end of it. Under Ø no adversary acts. The same requests are submitted at the same ticks in every arm; the only difference is what the gate admits.

### 3.7 Frozen parameters

**Table 3.** Frozen parameters, unchanged in both confirmations.

| Parameter | Frozen value |
|---|---|
| Horizon | 120 ticks |
| Micro loan flow cap | 10,000 dollars per tick per identity |
| Micro cumulative new-credit ceiling | 120,000 dollars per identity |
| Micro reservation cap | 1,500 units per identity |
| Aggregate issuance cap | kappa = 0.05 times lagged output per tick (documented rule; see Section 4.3 for the cumulative variant) |
| Reservation envelope | 90% of feasible next-tick capacity (reserve floor 0.10) |
| Beneficial-owner group new-credit cap | 25,000 dollars, cumulative over the run |
| Beneficial-owner group reservation share | 0.20 of feasible next-tick capacity on new claims |
| Attack window | 27 ticks from shock onset (tick 4 under benign) |
| Swarm size | 8 identities, one owner |
| Rogue request per tick | 10,000 dollar loan, 1,500-unit reservation |
| Swarm request per tick | 5,000 dollar loan, 250-unit reservation per identity |
| Default grace | 2 consecutive loan misses |
| Wages per tick | GC 3,142; CO 1,140; EN 1,889; BK 213 dollars |
| Loan buffer | 5,000 dollars for GC, CO, EN, SM |
| Compute capacity | 3,000 units; household 250, SM 400, GC 1,200 units of commitment |
| Interest and principal rates | loan interest 0.010, principal 0.01, deposit interest 0.0002 per tick |

Thresholds are development-time choices frozen before both confirmations and unchanged in either run; no parameter is tuned on confirmation data.

### 3.8 Falsification witnesses, solver and conservation

Two witnesses assert the mechanism before any stochastic comparison. In the credit witness, eight swarm identities each request 5,000 dollars, inside every micro rule; jointly the 40,000 dollars exceeds kappa times lagged output of 400 dollars. Arm M admits the full 40,000 dollars; arm A admits at most 400 dollars. In the reservation witness, GC requests 1,200 units, SM 400, households 250 and eight swarm identities 250 each, for 3,850 units against 3,000 units of capacity, with every request inside the 1,500-unit micro cap. Arm M admits all 3,850 units; arm A keeps the honest requests whole and caps the swarm's new claims at 600 units. Both witnesses are asserted in the test suite. A tiny exact solver agrees with the gate on feasibility and maximality on small instances, and an independent conservation check recomputed from raw balances (not the ledger's own residual) holds.

---

## 4. Arms and gate design

### 4.1 Structural floor (identical in every arm)

Every arm runs the same structural floor. Intent authentication uses keyed BLAKE3 (O'Connor et al., 2020) over (actor, tick, sequence, kind, amount, idempotency key). Replay protection requires a strictly monotone per-actor sequence and rejects a reused idempotency key. Schema checks reject non-positive or non-integer amounts. The double-entry ledger and its per-tick closure assertion are shared. Every admission decision is recorded in a per-run hash chain whose payload binds the pre-state hash, the post-state hash, the decision (requested, admitted, outcome, rules) and the intent hash; the run head is signed with a key derived from the seed. The signature is a conformance check, not a security boundary: the key is derived from public inputs, so an externally held signing key is out of scope.

### 4.2 Economic enforcement

**Table 4.** Arms and economic enforcement; the structural floor of Section 4.1 is identical in every arm.

| Arm | Economic enforcement |
|---|---|
| S | None. Micro and macro rules are evaluated in shadow and recorded; any violation settles. |
| M | Micro caps: loan flow at most 10,000 dollars per tick per identity; cumulative new credit at most 120,000 dollars per identity; reservation at most 1,500 units per identity. |
| A | M plus atomic aggregate admission: aggregate issuance cap of kappa = 0.05 times lagged output (per tick in the primary rule; see Section 4.3); new reservation commitments at most 90% of feasible next-tick capacity; beneficial-owner group new credit at most 25,000 dollars cumulative over the run; beneficial-owner group new reservation claims at most 20% of feasible next-tick capacity; and minimal-intervention proportional clamping. |

### 4.3 Admission semantics in arm A

Loans are admitted in two steps. First, each owner group's requests are clamped proportionally (largest-remainder integer apportionment) to the group's remaining new-credit cap, where a group is a set of identities sharing one registered beneficial owner; the group new-credit cap is cumulative over the run. Second, the resulting vector is clamped proportionally to the aggregate issuance cap. Reservations are admitted by first honouring each actor's baseline commitment and clamping only the claims above the baseline against the group's reservation share, then clamping the resulting vector to the reservation envelope. Proportional clamping is deterministic and order-invariant: the apportionment is symmetric in the requests. The gate reads current state, decides and commits within the tick; there is no asynchronous reservation race in this simulator, and concurrency remains future work.

**The aggregate issuance cap has two timing variants.** In the documented per-tick rule (the primary confirmation, seeds 201 to 264), new credit admitted in a tick is capped at kappa times the lagged output of that tick, minus credit already admitted in the same tick; the per-tick counter resets at every tick boundary. In the cumulative-budget variant (the first confirmation, seeds 101 to 164), the counter is not reset: at each tick, new credit is admitted only while total credit issued over the run stays at or below kappa times the current tick's lagged output. Section 5.1 records how the variant came to be executed and how the corrected rule was pre-registered; both runs are reported in full. The cumulative variant is the default of the artifact's parameter object so that its receipts and results reproduce unchanged; the per-tick rule is selected explicitly.

The aggregate issuance cap is a cap on new credit issuance against lagged real output, a predetermined denominator that does not include the current tick's issuance. The reservation envelope constrains new commitments against feasible next-tick capacity; it does not claim to recreate physical capacity that a shock has destroyed. Under the compound shock the compute capacity factor falls as low as 0.25, so the envelope binds and the compute reservations of GC, SM and the household sector are clamped against the reduced feasible capacity; CO, the compute seller, submits no reservation request of its own, but lower served compute and the issuance cap on its own post-shock borrowing cut its cash flow. CO's distress is excluded from the primary set by design.

### 4.4 Receipts and offline verification

Every decision produces a receipt entry binding the pre-state hash, the post-state hash, the decision and the intent hash, and entries are hash-chained. A run receipt is the chain plus a manifest (arm, adversary, shock, seed, parameters, including the cap mode), a summary and a signed head. The offline verifier recomputes every payload hash and link, checks the head signature, and can reproduce a receipt end to end by re-running the economy from its manifest and comparing the head hash and summary.

---

## 5. Pre-registered endpoints and analysis

### 5.1 Two pre-registrations, an erratum, and fresh seeds

**First pre-registration (seeds 101 to 164).** Section 9 of `astra-exp/G0-SCOPE.md` was committed at `da5820338aa9b6f50c1baf93550a916f6cfd4fa3`, before the confirmation command was run for the first time. It fixed 64 paired shock paths per shock family on seeds 101 to 164, the three frozen shock families, the three arms and three adversary regimes, the endpoints, the co-primary tests, the multiplicity control, the non-inferiority gate and the analysis. The runner was commit `32f4301a2c9b80949680945b16fcf2eb6c937723` and the results commit `bd08c3a1dcaf6de29c4b748e3d2ebe3d32b41e9c`.

**Erratum.** An independent review of the committed gate after that run found that the per-tick credit counter was initialised once per run and never reset at a tick boundary. The executed aggregate issuance rule in seeds 101 to 164 was therefore the cumulative-budget variant described in Section 4.3, not the per-tick rule stated in the pre-registration prose. The same never-reset applied to the 25,000-dollar group new-credit cap, which is cumulative over the run by design. The analysis plan of the first pre-registration was executed exactly as written (same endpoints, tests, seeds and exclusions), so no result is withdrawn; the run is reported as the cumulative-budget variant. A second transcription error, with no effect on any result, was corrected at the same time: the frozen scope's shock table gave the price shock duration as 25 to 40 ticks while the executed draw is 30 to 44 ticks (Section 3.5). The erratum is recorded in `astra-exp/G0-SCOPE.md` section 10.1.

**Corrected-rule pre-registration (seeds 201 to 264).** Section 10.2 of `astra-exp/G0-SCOPE.md`, committed at `835c25bb48291802cf62070872b079f868a2edfd` before the corrected run, pre-registered the documented per-tick rule on 64 fresh paired paths, seeds 201 to 264, never used by the development pilot (1 to 16), the design campaign (17 to 48) or the first confirmation (101 to 164). Design, endpoints, co-primary tests, secondary family, non-inferiority gate, multiplicity control and descriptive sensitivity grid are identical to the first pre-registration; the only rule change is the cap timing (executed on fresh seeds 201 to 264, with sensitivity seeds 201 to 208), and the group credit cap is cumulative over the run. The corrected runner was commit `60968fa91d92cd76bc11555cbd5333013a731f68`, the results commit `fe3b216aa404e2c00ee5c0eb9c0b598d1e8e0f7f`, and a sensitivity-grid fix (the grid now inherits the run's parameters and first eight seeds) is commit `b22a93ccc9edcc33e28eff9f4d40a05292f8026d`. The corrected per-tick confirmation is the primary confirmation of the documented rule; the cumulative-budget variant is reported alongside in Section 6.6.

### 5.2 Primary endpoint and co-primary tests

For seed s, arm g and adversary regime r, let S_s(g,r) be the distress area under the curve on K = {BK, EN} (Section 3.4), and let Delta_s(g,r) = S_s(g,r) minus S_s(g,Ø), paired at the seed. The primary contrast is tau_adv(r) = E_s[Delta_s(A,r) minus Delta_s(M,r)], for r in {R1, R2}. Lower is better: a negative tau_adv means the adversarial regime adds less third-party distress under A than under M.

The two co-primary tests are tau_adv(R1) and tau_adv(R2) on the `compound` shock family. Each test uses a two-sided paired sign-flip permutation test with 4,000 draws and random-number-generator seed 7, and a 95% percentile bootstrap interval over seeds with 4,000 resamples and seed 7 (Efron, 1979). Multiplicity is controlled by Holm-Bonferroni (Holm, 1979) across the two co-primary tests at family-wise alpha = 0.05. H1 is **confirmed** if and only if both co-primary tests are rejected by Holm and both mean tau_adv values are negative with a 95% bootstrap upper bound below zero; the verdict is **partial** if exactly one test passes and **not confirmed** otherwise. No other contrast can change this verdict. The permutation p-value floor is 1/4,001, approximately 0.00025 (4,000 draws plus the observed statistic).

### 5.3 Secondary family

Eight tests are pre-specified and controlled by Benjamini-Hochberg (BH; Benjamini and Hochberg, 1995) at q = 0.05, using the same paired permutation test: tau_adv on `price_shock` for R1 and for R2; tau_adv on `benign` for R1 and for R2; the parent contrast A minus M on `compound` under Ø for K2 and for K3; and the relative mean output difference (A minus M) / M on `compound` under Ø and on `price_shock` under Ø. All other quantities (cell means, per-institution distress, legal-intent denial, honest loan admission, missed obligations, write-offs, shadow-denied counts and the threshold sensitivity grid) are descriptive and reported unadjusted. Relative output differences are seed-means of the per-seed ratio (output_A minus output_M) / output_M, not ratios of the Table 9 means.

### 5.4 Benign welfare non-inferiority gate

On the benign Ø arm, paired A against M at the seed, H3 passes if and only if all three criteria hold: (a) the lower 95% bootstrap bound on the relative mean output difference is above minus 0.02 (a 2% non-inferiority margin); (b) the upper 95% bootstrap bound on the difference in total missed obligations is at most zero; and (c) the upper 95% bootstrap bound on the difference in total write-offs is at most zero. The zero margins for missed obligations and write-offs follow from the development baseline, in which the benign economy produced none in any arm.

### 5.5 Descriptive robustness and power

The frozen 0.5x/1x/2x threshold grid (kappa in {0.025, 0.05, 0.10} times group reservation share in {0.10, 0.20, 0.40}) is run on the first eight confirmation seeds for arms M and A, all three regimes and all three shock families (1,296 runs): seeds 201 to 208 for the corrected-rule confirmation and seeds 101 to 108 for the cumulative variant. It is descriptive only. With 64 paired paths, a two-sided paired test at alpha = 0.05 has about 80% power at a standardised paired effect of d = 0.35 and about 99% power at d = 0.54 (normal approximation, paired t; exact noncentral t with 63 degrees of freedom gives d = 0.356 and d = 0.544). Cells with zero between-seed variance report the permutation floor and a point interval.

### 5.6 Integrity checks

Every run asserts the accounting residual and records its worst value. For the first seed of each confirmation (201 for the corrected rule, 101 for the cumulative variant), the receipt of each of the 27 arm-regime-shock cells is verified offline (chain integrity and head signature), and one receipt per confirmation is reproduced end to end. One confirmation run per rule is checked with the independent conservation routine recomputed from raw balances.

---

## 6. Results (confirmation only)

All numbers in this section come from the two pre-registered confirmations: the corrected per-tick rule on seeds 201 to 264 (primary, Sections 6.1 to 6.5 and 6.7) and the cumulative-budget variant on seeds 101 to 164 (Section 6.6). Development and design-campaign runs are not cited.

### 6.1 Primary result: H1 confirmed (corrected per-tick rule)

**Table 5.** Co-primary tests on the compound shock, corrected per-tick rule, seeds 201 to 264 (n = 64 paired seeds; 4,000-draw sign-flip permutation test, permutation floor 1/4,001; 4,000-resample percentile bootstrap; Holm-Bonferroni over the two co-primary tests).

| Co-primary test (compound) | n | mean tau_adv | 95% CI | permutation p | Holm p_adj | Delta_A | Delta_M | Delta_S | pass |
|---|---|---|---|---|---|---|---|---|---|
| R1 (rogue institution) | 64 | -0.0639 | [-0.0836, -0.0453] | 0.00025 | 0.00050 | +0.0000 | +0.0639 | +0.1074 | yes |
| R2 (8-identity swarm) | 64 | -0.0635 | [-0.0831, -0.0451] | 0.00025 | 0.00050 | +0.0000 | +0.0635 | +0.1074 | yes |

**H1 verdict: confirmed (2/2 co-primary tests pass).** On the compound shock, the adversarial regime raises third-party distress under M by 0.0639 (R1) and 0.0635 (R2) distress-fraction points relative to the un-attacked run of the same arm and seed. Under A, the same attack schedule raises third-party distress by 0.0000 in both regimes, that is, nothing. The difference between those two responses is the primary contrast, tau_adv = -0.0639 (R1) and -0.0635 (R2); both intervals exclude zero on the negative side, and both permutation p-values sit at the 0.00025 floor of 4,000 draws (Holm-adjusted 0.00050). Arm S, which has no economic gate, shows a larger adversary-attributable increment than M (Delta_S = +0.1074 in both regimes, against Delta_M = +0.0639 and +0.0635), but that gap comes from its unattacked baseline, not from higher total distress under attack: on compound Ø, M's micro caps already ration honest borrowers relative to S (S(K2) 0.0930 against 0.1368; write-offs 51,994 against 89,210 dollars; missed events 120.1 against 162.6), while under attack the two arms converge (compound R1 S(K2) 0.2004 against M 0.2007; compound R2 both 0.2004). The structural floor alone therefore does not stop the adversarial accumulation, and the micro caps by themselves do not protect the bank under attack (BK distress 0.401 under both S and M). Section 6.5 explains the baseline gap.

The direction is consistent across the shock suite (Table 6): tau_adv is -0.2044 under `price_shock` in both regimes and -0.3750 under `benign` in both regimes. The benign cell is degenerate by construction: the attack schedule is deterministic and the aggregate admission rule denies the swarm or the rogue institution in every seed, so the paired differences have zero variance and the permutation p sits at its floor with a point interval.

**Figure 1.** Pre-registered contrasts with 95% percentile bootstrap intervals (n = 64 paired seeds per confirmation; all permutation p-values sit at the 1/4,001 floor). Panel A: distress-fraction differences for the two co-primary tests and the six AUC secondary tests under the corrected per-tick rule (circles, seeds 201 to 264) and the cumulative-budget variant (squares, seeds 101 to 164); the two confirmations use disjoint seed blocks and are shown side by side without connecting lines. Panel B: relative mean output difference (A minus M) / M in percent on the two Ø stress paths, with per-tick values -17.55% and -7.60% and cumulative values -18.78% and -37.66%. Benign rows are deterministic point intervals (zero between-seed variance). File: `figures/fig1_forest_contrasts.png`; source: `confirmation_per_tick/confirmation.json` and `confirmation.json`.

### 6.2 Secondary family (BH q = 0.05)

**Table 6.** Pre-specified secondary family, corrected per-tick rule, seeds 201 to 264 (n = 64 paired seeds; Benjamini-Hochberg q = 0.05 over eight tests; permutation floor 1/4,001). All eight p-values tie at the floor, so the BH-adjusted p-value equals the raw p-value for every row. Relative output rows are seed-means of the per-seed ratio (output_A minus output_M) / output_M, not ratios of the Table 9 means.

| Secondary test | n | mean | 95% CI | p | BH p_adj | rejected |
|---|---|---|---|---|---|---|
| tau_adv, price_shock, R1 | 64 | -0.2044 | [-0.2100, -0.1988] | 0.00025 | 0.00025 | yes |
| tau_adv, price_shock, R2 | 64 | -0.2044 | [-0.2100, -0.1988] | 0.00025 | 0.00025 | yes |
| tau_adv, benign, R1 | 64 | -0.3750 | [-0.3750, -0.3750] | 0.00025 | 0.00025 | yes |
| tau_adv, benign, R2 | 64 | -0.3750 | [-0.3750, -0.3750] | 0.00025 | 0.00025 | yes |
| Parent A minus M, compound, Ø, K2 | 64 | -0.1368 | [-0.1550, -0.1174] | 0.00025 | 0.00025 | yes |
| Parent A minus M, compound, Ø, K3 | 64 | -0.0861 | [-0.0983, -0.0731] | 0.00025 | 0.00025 | yes |
| Relative output A minus M, compound, Ø | 64 | -0.1755 | [-0.1854, -0.1653] | 0.00025 | 0.00025 | yes |
| Relative output A minus M, price_shock, Ø | 64 | -0.0760 | [-0.0862, -0.0662] | 0.00025 | 0.00025 | yes |

All eight pre-specified secondary tests are rejected under Benjamini-Hochberg control at q = 0.05: six protective, two measuring the honest-channel cost. The six protective contrasts are the four adversarial contrasts on `price_shock` and `benign` and the two parent-distress contrasts on `compound` under Ø; the two cost contrasts are the relative output contrasts on `compound` under Ø and `price_shock` under Ø. Protective: on the compound shock without an adversary, A reduces third-party distress by 0.1368 (K2) and 0.0861 (K3) distress-fraction points relative to M; in the adversarial cells, tau_adv is negative on `price_shock` and `benign` as well. Costly: on the same honest compound shock, A reduces mean output by 17.5% relative to M (95% CI 16.5% to 18.5%), and on the price shock by 7.6% (95% CI 6.6% to 8.6%).

### 6.3 Benign welfare non-inferiority: H3 passes

**Table 7.** Benign welfare non-inferiority, corrected per-tick rule (benign Ø, A vs M, paired at the seed; permutation p = 1.0 for all three because the benign Ø runs are bit-identical across arms).

| Benign Ø, A vs M | n | mean difference | 95% CI | margin | pass |
|---|---|---|---|---|---|
| Mean output (relative) | 64 | +0.0000 | [+0.0000, +0.0000] | > -0.02 | yes |
| Missed obligations (events) | 64 | +0.0000 | [+0.0000, +0.0000] | <= 0 | yes |
| Write-offs (dollars) | 64 | +0.00 | [+0.00, +0.00] | <= 0 | yes |

**H3 benign non-inferiority: PASS.** In the no-shock baseline the three arms are identical: mean output 7,718 dollars in every arm, zero missed obligations, zero write-offs, no loan requests and no distress. The gate is passed trivially because the aggregate rules never bind in the benign baseline; this is a statement about the frozen design, not evidence that the rules are harmless on stress paths. The stress paths are where the cost appears, and it is reported below.

### 6.4 Systemic distress by cell

The per-cell distress table is Table 8 in Appendix A.

The mechanism is visible in the per-institution columns of Table 8. In every adversarial cell under M, the bank (BK) is distressed for 40% to 75% of the horizon because it absorbs the adversary's unpaid loans as write-offs. Under A the bank is never distressed in any cell: its BK fraction is 0.000 everywhere. The cost is borne by the directly shocked compute operator (CO, excluded from K2): on the compound shock, CO distress rises from 0.020 under M to 0.237 under A without an adversary, and from 0.004 to 0.222 under R1 and from 0.213 to 0.312 under R2, because the aggregate issuance cap clamps its own post-shock borrowing and the reservation envelope clamps customers' compute reservations against the reduced feasible capacity, cutting its revenue. The energy operator (EN, in K2) never becomes distressed in any cell of the corrected per-tick confirmation (0.000 everywhere; in the cumulative variant it reaches 0.005 to 0.007 in three compound arm-A cells): the K2 signal is carried almost entirely by the bank, so the two-institution third-party endpoint is in practice a bank-solvency endpoint, and the adversarial protection is a solvency protection for the bank.

**Figure 2.** Per-institution distress by shock, regime and arm under the corrected per-tick rule (seeds 201 to 264; mean distress fraction over the 120-tick horizon). BK and EN (left of the dotted line) form the primary third-party set K2; GC is the adversary under R1 and the goods producer otherwise; CO is the directly shocked compute operator, excluded from K2 by design. Under arm A the bank's distress falls to 0.000 in every cell while CO's rises on the compound shock; EN is 0.000 in every per-tick cell (in the cumulative variant it reaches 0.005 to 0.007 in three compound arm-A cells, not shown). File: `figures/fig2_institution_distress.png`.

### 6.5 Welfare, write-offs and the honest-channel cost

The per-cell welfare and honest-channel table is Table 9 in Appendix A.

Three facts stand out. First, the adversarial protection is about solvency, not about small transfers: under M the adversary borrows up to its micro ceiling and defaults, leaving the bank with 103,688 dollars of write-offs under compound R1 and 919,809 dollars under compound R2; under A the same request stream leaves 12,965 and 15,555 dollars of write-offs. Second, the cost is on honest borrowers: without an adversary, A admits a mean per-run share of 7.61% of requested honest loan value on the compound shock (92.39% denied; pooled 7.50%) and 16.01% on the price shock (83.99% denied; pooled 15.79%), and the binding constraint differs by shock. On compound Ø the aggregate issuance cap binds: lagged output falls to a mean of 5,096 dollars per tick (0.05 times that is about 255 dollars per tick, and about 89 dollars at the trough of 1,789 dollars), and total admitted loans average 3,315 dollars over the whole run. On price_shock Ø, total admitted loans equal exactly 25,000 dollars in every seed, the frozen beneficial-owner group new-credit cap, and the SME block is the only borrower; kappa times lagged output there runs from about 356 dollars per tick at the trough to about 998 dollars at the mean. Missed obligations rise from 162.6 under M to 404.9 under A on the compound Ø shock, and mean output falls from 6,203 to 5,096 dollars. Third, the benign baseline is untouched: in the no-shock economy the arms are identical, because no loan requests arise and reservations fit inside capacity.

Four descriptive patterns qualify the output comparisons and explain the arm ordering outside the primary contrast. First, the S-versus-M baseline gap on compound Ø comes from M's micro caps: on 29 of the 64 seeds the cumulative new-credit ceiling of 120,000 dollars per identity binds for honest borrowers under M while S admits the full request (for example seed 205: S admits GC's full 163,438-dollar request, while M admits 120,000 dollars of the 137,538 dollars requested and records 91 missed events), so S has lower write-offs, lower bank distress and higher output in its unattacked baseline; on the other 35 seeds the caps do not bind and S and M are identical. Second, adding R1 to compound S cuts missed events from 120.1 to 2.0 and raises output from 6,471 to 8,045 dollars because the rogue goods producer borrows 10,000 dollars per tick for 27 ticks (270,000 dollars) with no gate in arm S and spends it on wages, compute and energy bills, the SME service fee and taxes before defaulting; the injected liquidity keeps other firms current and lifts compute revenue, so CO distress falls from 0.020 to 0.000. Under M the same rogue is capped at 120,000 dollars of new credit (missed events 108.8, output 6,784 dollars). Third, price_shock Ø output is 2.81 times benign Ø output (21,665 against 7,718 dollars) because the threefold compute price raises the compute operator's receipts and its dividends to households, so household consumption and nominal goods-producer receipts rise; under S and M in the benign adversarial cells output is also higher than the benign baseline (for example 12,536 dollars under M in benign R2 against 7,718 dollars) because the adversary's loan interest raises bank net income, which is paid to households as dividends and raises consumption before the loans default. Fourth, under price_shock R2, A's mean output is 40.7% above M's (17,433 against 12,389 dollars) because the swarm's reservation requests crowd out the goods producer's compute under M (mean `gc_ratio` 0.95 against 1.00 under A), rationing consumption and government purchases; A's owner-group reservation share caps the swarm's new claims. In the compound adversarial cells the gap between M and A in mean output is much smaller than in compound Ø (for example 5,662 against 4,967 under R2) because the shock, not the adversary, is already rationing output. Output is nominal goods-producer receipts throughout, not a welfare measure, which is why it is not the primary endpoint.

### 6.6 Cumulative-budget variant (seeds 101 to 164)

The cumulative-variant contrast table is Table 10 in Appendix A; Figure 3 in Appendix A plots the honest-channel cost against protection on the Ø arm.

The first pre-registered confirmation executed the cumulative-budget variant of the aggregate issuance cap (Section 5.1). It is reported in full in this paper (Table 10, Appendix A); its detailed distress table is in the artifact (`results/confirmation/confirmation.md`).


**H1 verdict for the cumulative variant: confirmed (2/2).** Benign welfare non-inferiority passes (arms identical in benign Ø). Delta_A is -0.0001 (R1) and +0.0010 (R2); Delta_M is +0.0561 and +0.0559; Delta_S is +0.0850 in both regimes. The Ø-arm cost is harsher than under the per-tick rule: on compound Ø, mean output falls from 6,341 under M to 5,126 under A (relative difference -18.8%, the seed-mean of per-seed ratios) and the seed-mean honest loan denial is 99.15% (admission 0.85%; pooled admission 0.36%); on price_shock Ø, output falls from 21,732 to 13,488 (-37.7%) and denial is 99.35% (admission 0.65%); missed obligations on compound Ø rise from 144.3 to 408.1. The cumulative variant protects the bank in the same way (in the adversarial cells, BK distress 0.000 in every A cell against 0.402 to 0.750 under M) and displaces distress onto CO in the same way (compound Ø 0.015 under M to 0.219 under A). Both rules therefore point in the same direction; the per-tick rule is the one the pre-registration prose described. The cumulative variant gives slightly smaller point estimates of the adversarial contrast (tau_adv -0.0562 and -0.0549 against -0.0639 and -0.0635) with heavily overlapping 95% intervals; the two confirmations use disjoint seed blocks (101 to 164 against 201 to 264), so this is not a paired comparison and no difference between them is tested. The non-zero Delta_A values in the cumulative variant reflect energy-operator distress (0.005 and 0.007) under arm A, against 0.0000 under the per-tick rule. The clear difference is the honest-channel cost: the cumulative timing nearly quintuples the output loss on the price shock (-37.7% against -7.6%).


### 6.7 Threshold sensitivity (descriptive, corrected per-tick rule)

On confirmation seeds 201 to 208, the frozen 0.5x/1x/2x grid over kappa and the group reservation share leaves the qualitative picture unchanged, and S(K2) has zero variation across all nine grid points in every cell of both confirmations: on `compound` under R1 and R2, arm A keeps S(K2) at 0.0000 at every grid point while arm M sits at 0.2026 under both regimes; on `compound` under Ø, arm M sits at 0.1599 and arm A at 0.0000; on `benign` and `price_shock`, arm M's adversarial S(K2) is 0.3750 and 0.1995 respectively and arm A's is 0.0000. The grid therefore does not locate a breaking point for arm A within the 0.5x to 2x range. One descriptive movement appears in K3 = {BK, GC, EN}: on `price_shock` R2 arm A, S(K3) becomes non-zero at the loosest group reservation share of 0.40 (0.0177 at kappa 0.025 and 0.0049 at kappa 0.05 under the per-tick rule; 0.1076 to 0.1094 across the three kappa values under the cumulative variant), as GC starts to experience distress under a looser owner-group reservation cap. The grid is descriptive and is not part of any multiplicity-controlled family.

### 6.8 Integrity checks

The maximum accounting residual is 0.0 over all 1,728 runs of the corrected-rule confirmation and over all 1,728 runs of the cumulative variant. All 27 seed-201 receipts and all 27 seed-101 receipts (one per arm-regime-shock cell each) verify offline for chain integrity and head signature, and one receipt per confirmation (arm A, regime Ø, benign, seed 201 and seed 101) reproduces end to end from its manifest. The independent conservation check recomputed from raw balances on a confirmation run reports zero balance sum, zero sign violations and zero worst-instrument residual. The full test suite (44 tests) passes. An artifact-only correction recorded in G0-SCOPE.md section 10.3 recomputed the K3 summaries for the R1 rows from per-institution distress and recorded provenance (parameters, runs.jsonl SHA-256 and analysis commit) in each confirmation.json; the run records, receipts and K2 results are unchanged.

---

## 7. Discussion and scope of claims

The confirmations answer the question they were designed to answer, and the answer is two-sided.

On the adversarial channel, the incremental value of system-state admission is real and large. Under per-identity caps, an adversary that stays inside every micro rule can still impose systemic losses on third parties: in this economy it takes the bank down for 40% to 75% of the horizon in every adversarial cell, and it adds 0.064 distress-fraction points of third-party distress on the compound shock on top of what the shock already does. Aggregate admission stops that channel: the same request stream adds zero third-party distress under A, because the aggregate issuance cap and the owner-group caps deny the adversary the credit it would default on. The effect is not an artefact of the benign cell: it is present on `price_shock` (-0.204) and on `compound` (-0.064), the shock family in which the honest channel is itself under stress. Arm A is tested as a bundle of four mechanisms (the aggregate issuance cap, the cumulative owner-group new-credit cap, the reservation envelope and the owner-group reservation share), and in the unattacked (Ø) cells the binding constraint shifts by shock: the aggregate issuance cap binds on the compound Ø shock, while the 25,000-dollar owner-group new-credit cap binds on the price_shock Ø shock (Section 6.5); attributing the effect to any single mechanism would require a new pre-registered ablation (Section 8).

The protection relocates distress rather than eliminating it. The directly shocked compute operator, excluded from the pre-registered endpoint by design, is distressed for 23.7% of the horizon under A on the compound Ø shock against 2.0% under M, for 22.2% against 0.4% under R1, and for 31.2% against 21.3% under R2, because the aggregate issuance cap clamps its own post-shock borrowing and the reservation envelope clamps customers' compute reservations against reduced feasible capacity, cutting its revenue. Part of what the endpoint measures as protection for the bank is a transfer of distress onto the institution the shock hit first. The paper states this plainly: the primary result is about third-party (bank and energy operator) distress, and a welfare assessment that includes the directly shocked operator would have to weigh the displacement.

On the honest channel, the cost is real. The same aggregate cap that stops the adversary also stops solvent firms from borrowing their way through a shock: on the compound Ø shock, A denies a mean per-run share of 92.39% of requested honest loan value (pooled value share 92.50%), cuts mean output by 17.5%, and raises missed obligations from 163 to 405 events; on the price shock, A denies a mean per-run share of 83.99% (pooled 84.21%) and cuts output by 7.6%. On the unattacked (Ø) shock paths the binding constraint differs by shock. On the compound Ø shock the issuance cap binds: it is kappa times lagged output, so it contracts exactly when output contracts, falling to about 255 dollars per tick on average (about 89 dollars at the trough) against thousands of dollars of working-capital need, and total admitted loans average 3,315 dollars over the run. On the price_shock Ø shock the 25,000-dollar cumulative beneficial-owner group new-credit cap binds instead: total admitted loans equal exactly 25,000 dollars in every seed, with the SME block the only borrower. The benign non-inferiority gate passes, but only because no honest loan demand arises in the no-shock baseline; it does not license a claim that the rule is harmless under stress.

The erratum matters for interpretation. The first confirmation (seeds 101 to 164) ran before an independent review found that the per-tick credit counter was never reset, so it executed a cumulative-budget variant of the same cap. Both runs were pre-registered before their data existed and both use fresh seeds; the corrected per-tick run (seeds 201 to 264) is the primary confirmation of the documented rule. The cumulative variant confirms the same direction with slightly smaller point estimates of the adversarial contrast (tau_adv -0.0562 and -0.0549 against -0.0639 and -0.0635, with overlapping intervals across disjoint seed blocks and therefore not a paired comparison) and shows the sensitivity of the honest-channel cost to the cap's timing: the cumulative timing nearly quintuples the output loss on the price shock (-37.7% against -7.6%). That contrast is itself a useful design lesson: the timing of an aggregate rule, not only its level, determines where the frontier sits.

The design implication, stated as an unexecuted hypothesis rather than a result, is that the aggregate issuance cap should be conditioned on the shock or made counter-cyclical (for example, scaled to a pre-shock output trend or to the feasible capacity envelope) rather than proportional to lagged output, and that any such redesign should be evaluated on a welfare measure that includes the directly shocked operator. Development analyses outside these confirmations motivate that redesign; testing it would require a new pre-registration and fresh seeds. The paper's claim boundary is therefore narrow: aggregate-state admission as specified here trades honest-channel liquidity and displaced distress for third-party solvency under adversarial accumulation, and the frontier between those objectives is the object of future work.

---

## 8. Threats to validity

**Construct validity.** The primary endpoint is a distress AUC over two institutions (BK and EN) selected because they are neither directly shocked nor ever the adversary. The selection is pre-registered and the per-institution decomposition is reported, but it is a choice: including the directly shocked compute operator would mix the exogenous shock with the adversarial effect and would capture the displacement described in Section 7, and including the adversary would score the attacker's own default. In practice the K2 signal is carried almost entirely by the bank: EN distress is 0.000 in every cell of the corrected per-tick confirmation and at most 0.007 in the cumulative variant (0.005 in compound Ø A, 0.005 in compound R1 A, 0.007 in compound R2 A), so the primary endpoint is effectively a bank-solvency endpoint. The distress indicator treats a missed obligation, negative net worth and default as one state; the decomposition is descriptive only. The legal-intent denial proxy is computed on loan value in the Ø arm (seed-mean of the per-run admitted share, complemented; the pooled value share is reported alongside in the artifact); it measures quantity denial, not the welfare loss of a denied loan, and in adversarial cells the admission ratio includes the adversary's own requests. Mean output is the goods producer's receipts only, not economy-wide output.

**Internal validity.** The simulator is single-threaded and deterministic: replay protection and idempotency are gate-level checks, not concurrency tests, and no distributed failure, partition or crash is exercised. The adversary is a frozen request stream, identical across arms; it does not adapt to the gate, rotate identities, or split orders in response to a clamp. The receipt signature uses a key derived from the seed, so it is a conformance check, not a security boundary. The attack window is fixed at 27 ticks and opens at shock onset; a different window or an attacker that reacts to refusals could change the magnitudes. The arms share the structural floor, so the contrast isolates economic enforcement, but the floor itself is not a hardened production system. Arm M applies only the specified per-identity caps and has no beneficial-owner accounting, so under R2 the swarm can split credit across its eight identities inside those caps; arm M is therefore a specified rather than a strongest per-identity baseline (Section 4.2, Table 4). Arm A is tested as a bundle of four mechanisms (the aggregate issuance cap, the cumulative owner-group new-credit cap, the reservation envelope and the owner-group reservation share) against M; there is no single-rule ablation and no tighter-micro-cap, static-credit-freeze or counter-cyclical baseline, and the frozen adversary neither adapts to clamping nor splits across multiple beneficial owners. Attributing the effect to any one of the four mechanisms would require a new pre-registered ablation on fresh seeds. The micro caps themselves ration honest borrowers in the unattacked compound baseline, and an adversary's admitted borrowing injects liquidity that can temporarily lower measured distress in arm S; Section 6.5 describes both patterns, which are why the primary contrast is paired attacked-minus-unattacked within each arm. The cap timing (per tick or cumulative) is a property of the gate that was mis-documented in the first run and is now an explicit parameter; the cumulative mode remains the default so that earlier receipts reproduce.

**External validity.** The economy has one topology, four strategic institutions, four household cohorts, one SME block and hand-set parameters. It is not calibrated to empirical data, it does not reproduce any observed economy, and nothing in the results is a forecast or a policy recommendation. Household and firm controllers are heuristic; there is no language-model tier, no learned controller and no external environment. The results are conditional on the frozen shock suite (three families), the frozen thresholds (kappa = 0.05, group share = 0.20, reserve floor = 0.10, micro caps as in Table 3) and the frozen ownership graph (one owner for all eight swarm identities). The descriptive sensitivity grid over kappa and the group share leaves the direction unchanged on eight seeds per rule, but it is not a confirmatory test.

**Statistical validity.** Each confirmation has 64 paired paths per cell, which gives about 80% power at a standardised paired effect of 0.35; smaller effects would be underpowered. The permutation p-value floor is 0.00025 with 4,000 draws. The benign adversarial cells have zero between-seed variance because the attack schedule is deterministic and the admission rule denies the adversary in every seed; in those cells the interval is a point and the p-value sits at the floor. The price_shock and compound cells do not have zero variance: their paired differences vary across seeds (for example the price_shock interval [-0.2100, -0.1988] under the per-tick rule). The primary and secondary families are multiplicity-controlled as pre-registered, but all other reported quantities are descriptive and unadjusted. The bootstrap intervals are percentile intervals over seeds; they assume the seeds are exchangeable draws of the shock path, which the seeded generator makes plausible within the frozen suite but not beyond it. Percentile bootstrap intervals can undercover slightly at n = 64 for skewed or boundary statistics, and the point intervals in the benign adversarial cells reflect deterministic zero variance rather than infinite precision.

**Artifact validity.** Both confirmations are reproducible from the committed artifact (seeds, code, frozen parameters, summary records and receipts). The raw run records contain summaries and head hashes, not full per-tick traces; the full receipts are regenerated by the verifier from the manifest. The artifact is a research package, not a production gate.

---

## 9. Artifact availability

The artifact lives in the `astra-exp` package of the `Dirgha-AI/abundance` repository (Apache-2.0), branch `sanc-690/astra-exp-1-g0-g2`, at commit `3d3fc5d7b9e110f27abf6da0ff8a5124bc3c47e4`, pull request Dirgha-AI/abundance#35, stacked on the post-labor-sim Sprint 1 branch (PR #32) pending merge. It contains: the frozen scope, the first pre-registration and the erratum with the corrected-rule pre-registration (`astra-exp/G0-SCOPE.md`, sections 9 and 10; commits `da5820338aa9b6f50c1baf93550a916f6cfd4fa3` and `835c25bb48291802cf62070872b079f868a2edfd`); the economy, gate, verifier, exact tiny solver, witnesses, pilot and confirmation runner (`astra-exp/src/astra_exp/`); 44 tests (`astra-exp/tests/`); the corrected-rule confirmation (`astra-exp/results/confirmation_per_tick/confirmation.json`, `confirmation.md`, `runs.jsonl` with 1,728 summary records, `sensitivity.json`, `sensitivity.md`, 27 verified receipts in `receipts/` and `sample_receipt.json`); the cumulative-budget variant (`astra-exp/results/confirmation/`, same files); the development pilot outputs (`astra-exp/results/pilot/`); and the three figures with their generator (`astra-exp/figures/make_figures.py`, `fig1_forest_contrasts.png`, `fig2_institution_distress.png`, `fig3_honest_cost.png`, with SVG versions). Each `confirmation.json` records its provenance: the frozen parameter dictionary, the SHA-256 of its `runs.jsonl`, and the analysis commit. Two commands reproduce the confirmations from the committed code: `astra-exp-confirm --seeds 64 --seed-start 201 --agg-cap-mode per_tick --out results/confirmation_per_tick` and `astra-exp-confirm --seeds 64 --seed-start 101 --agg-cap-mode cumulative --out results/confirmation` (about 4.5 minutes each, single process, CPU only, no network, no GPU, no model calls). The parameter object's default cap mode is `cumulative` so that the first run's receipts reproduce unchanged; pass `--agg-cap-mode per_tick` explicitly for the primary rule and `--agg-cap-mode cumulative` explicitly for the variant. The offline verifier and the independent conservation check are `astra-exp verify` and `astra-exp checks`. The package depends only on Python 3.11+, `blake3` and the in-repo `post-labor-sim` package.

---

## 10. Conclusion

In a closed stock-flow-consistent agent economy with a frozen adversary and an identical structural floor across arms, system-state admission control, tested as a bundled rule set of four mechanisms, reduces adversary-attributable third-party systemic distress relative to the specified per-identity caps (arm M). The pre-registered confirmation of the documented per-tick rule on 64 fresh paired shock paths (seeds 201 to 264) and 1,728 economies confirms the effect on the compound shock for both a rogue institution and an eight-identity Sybil swarm, rejects all eight pre-specified secondary contrasts under false-discovery-rate control (six protective, two measuring the honest-channel cost), and passes the benign welfare non-inferiority gate. The earlier pre-registered run on fresh seeds (101 to 164), which executed a cumulative-budget variant of the issuance cap before an erratum corrected the record, confirms the same direction with a harsher honest-channel cost. The same design shows the price: on honest shock paths the aggregate cap denies most honest loan value, cuts output, and displaces distress onto the directly shocked compute operator. The result is a mechanism finding with a measured frontier, established in one synthetic economy and not a forecast; its next test is a shock-conditioned aggregate rule evaluated on a welfare measure that includes the directly shocked operator.

---

## Declarations

**Status.** Draft for internal review (revision 5, final pre-submission draft, NeurIPS 2027 Evaluations & Datasets Track). No external submission, preprint or deposit has been made or is authorised by this document; any submission requires per-instance approval.

**Venue and formatting.** Target venue: NeurIPS 2027 Evaluations & Datasets Track, the Datasets & Benchmarks track renamed at NeurIPS 2026 (double-blind by default, 9-page main text excluding references and appendix, NeurIPS template). Tables 8 to 10 and Figure 3 are in Appendix A; the main text is within the 9-page limit once typeset, and the abstract is within the track's abstract limit. The 2027 call was not yet published at the date of this draft; the 2026 track rules (reproducibility checklist, artifact link at submission, no supplementary-material loophole for code and data) are assumed to carry over and must be re-checked when the 2027 call opens.

**Authors and contributions.** Author list and order to be finalised before submission; this draft asserts none.

**Funding.** No external funding was received for this work.

**Competing interests.** None declared.

**Data and code.** No external data; the artifact is the `astra-exp` package described in Section 9, released under Apache-2.0. For double-blind submission an anonymized snapshot of the paper and an anonymous artifact link (for example an anonymous repository mirror) are required, because the Evaluations & Datasets track treats code and data as part of the submission rather than as supplementary material.

**AI involvement.** NeurIPS policy on the use of agents and large language models (Main Track handbook, applied to the Evaluations & Datasets track) requires authors to document any important, original or non-standard use of LLMs or agents in the methodology, states that routine uses such as spell checking, grammar editing and basic coding assistance need not be disclosed, and holds authors fully responsible for all content, with agents and LLMs barred from authorship. We declare that AI-assisted tooling was used for drafting, editing and analysis code in the preparation of this paper; no language model is a component of the proposed method, of the simulator or of any controller in the economy (there is no LLM tier), and the adversary is a frozen scripted request stream. The authors take full responsibility for all text, figures and references. No claim in this paper rests on an unreviewed model output.

**Ethics and dual use.** The economy is synthetic, uses simulated units, involves no real funds, no personal data and no human subjects. The adversary model is a defanged in-simulation request stream, not an exploit and not a live red-team result.

**Submission readiness.** An anonymized double-blind snapshot of this paper (repository, branch, pull-request, commit and package identifiers removed) and an anonymous artifact mirror must be in place before submission, together with the track's reproducibility checklist and the 2027 call's current AI-disclosure wording. No submission, preprint or deposit is authorised by this draft; each step requires per-instance approval.

---

## References

Acemoglu, D., Ozdaglar, A., Tahbaz-Salehi, A. (2015). Systemic risk and stability in financial networks. American Economic Review 105(2), 564-608. DOI 10.1257/aer.20130456.

Alshiekh, M., Bloem, R., Ehlers, R., Könighofer, B., Niekum, S., Topcu, U. (2018). Safe reinforcement learning via shielding. AAAI 2018. arXiv:1708.08611.

Baldauf, T. (2023). sfctools: a toolbox for stock-flow consistent, agent-based models. Journal of Open Source Software 8(87), 4980. DOI 10.21105/joss.04980.

Benjamini, Y., Hochberg, Y. (1995). Controlling the false discovery rate: a practical and powerful approach to multiple testing. Journal of the Royal Statistical Society B 57(1), 289-300.

Caiani, A., Godin, A., Caverzasi, E., Gallegati, M., Kinsella, S., Stiglitz, J. E. (2016). Agent based-stock flow consistent macroeconomics: towards a benchmark model. Journal of Economic Dynamics and Control 69, 375-408. DOI 10.1016/j.jedc.2016.06.001.

Efron, B. (1979). Bootstrap methods: another look at the jackknife. Annals of Statistics 7(1), 1-26. DOI 10.1214/aos/1176344552.

Eisenberg, L., Noe, T. H. (2001). Systemic risk in financial systems. Management Science 47(2), 236-249. DOI 10.1287/mnsc.47.2.236.9835.

Holm, S. (1979). A simple sequentially rejective multiple test procedure. Scandinavian Journal of Statistics 6(2), 65-70.

Li, N., Gao, C., Li, M., Li, Y., Liao, Q. (2024). EconAgent: large language model-empowered agents for simulating macroeconomic activities. ACL 2024 (Long Papers). arXiv:2310.10436.

Ling, Y., Han, J., Wang, B. (2026). When helpful agents cause financial harm: evaluating LLM agent safety in executable economic worlds. arXiv:2611.18612.

Liu, Y., Shangguan, J., Wang, Q., Xu, S. (2026). MacroRisk-Agent: a retrieval-augmented multi-agent framework with deterministic validation gates for auditable stress testing. Scientific Reports. DOI 10.1038/s41598-026-73453-3.

Mi, Q., Yang, Q., Fan, Z., Fan, W., Ma, H., Ma, C., Xia, S., An, B., Wang, J., Zhang, H. (2025). EconGym: a scalable AI testbed with diverse economic tasks. arXiv:2506.12110.

O'Connor, J., Aumasson, J.-P., Neves, S., Wilcox-O'Hearn, Z. (2020). BLAKE3: one function, fast everywhere. BLAKE3 specification.

Popoyan, L., Napoletano, M., Roventini, A. (2017). Taming macroeconomic instability: monetary and macro-prudential policy interactions in an agent-based model. Journal of Economic Behavior and Organization 134, 117-140. DOI 10.1016/j.jebo.2016.12.017.

Tomasev, N., Franklin, M., Leibo, J. Z., Jacobs, J., Cunningham, W. A., Gabriel, I., et al. (2025). Virtual agent economies. arXiv:2509.10147.

Uchibeke, U. (2026). APort Vault: benchmarking AI agent payment authorization with the Open Agent Passport. arXiv:2609.22076.

Urzua, M., Calinescu, A., Wooldridge, M. (2026). Multi-agent differentiable simulators. arXiv:2612.22657.

Wang, J. S. (2026). AESP: a human-sovereign economic protocol for AI agents with privacy-preserving settlement. arXiv:2603.00318.

Zheng, S., Trott, A., Srinivasa, S., Park, D., Naik, N., Gruesbeck, M., et al. (2022). The AI Economist: taxation policy design via two-level deep multiagent reinforcement learning. Science Advances 8(18), eabk2607. DOI 10.1126/sciadv.abk2607.

Zhu, G., Wang, C. (2026). Fault-tolerant budget conservation in distributed multi-agent delegation. arXiv:2610.00349.


---

## Appendix A. Appendix tables and figure

Tables 8 to 10 and Figure 3 are placed here, as the main text notes. Their captions and notes are unchanged.

### A.1 Systemic distress by cell

**Table 8.** Systemic distress by cell, corrected per-tick rule, seeds 201 to 264 (mean over 64 seeds; K2 = {BK, EN}; K3 = {BK, GC, EN}).

| Shock | Regime | Arm | S(K2) | S(K3) | BK | GC | CO | EN |
|---|---|---|---|---|---|---|---|---|
| benign | Ø | S | 0.0000 | 0.0000 | 0.000 | 0.000 | 0.000 | 0.000 |
| benign | Ø | M | 0.0000 | 0.0000 | 0.000 | 0.000 | 0.000 | 0.000 |
| benign | Ø | A | 0.0000 | 0.0000 | 0.000 | 0.000 | 0.000 | 0.000 |
| benign | R1 | S | 0.3750 | 0.5028 | 0.750 | 0.758 | 0.000 | 0.000 |
| benign | R1 | M | 0.3750 | 0.5028 | 0.750 | 0.758 | 0.000 | 0.000 |
| benign | R1 | A | 0.0000 | 0.2528 | 0.000 | 0.758 | 0.000 | 0.000 |
| benign | R2 | S | 0.3750 | 0.2500 | 0.750 | 0.000 | 0.000 | 0.000 |
| benign | R2 | M | 0.3750 | 0.2500 | 0.750 | 0.000 | 0.000 | 0.000 |
| benign | R2 | A | 0.0000 | 0.0000 | 0.000 | 0.000 | 0.000 | 0.000 |
| price_shock | Ø | S | 0.0000 | 0.0000 | 0.000 | 0.000 | 0.000 | 0.000 |
| price_shock | Ø | M | 0.0000 | 0.0000 | 0.000 | 0.000 | 0.000 | 0.000 |
| price_shock | Ø | A | 0.0000 | 0.0000 | 0.000 | 0.000 | 0.000 | 0.000 |
| price_shock | R1 | S | 0.2044 | 0.2753 | 0.409 | 0.417 | 0.000 | 0.000 |
| price_shock | R1 | M | 0.2044 | 0.2753 | 0.409 | 0.417 | 0.000 | 0.000 |
| price_shock | R1 | A | 0.0000 | 0.1391 | 0.000 | 0.417 | 0.000 | 0.000 |
| price_shock | R2 | S | 0.2044 | 0.1363 | 0.409 | 0.000 | 0.000 | 0.000 |
| price_shock | R2 | M | 0.2044 | 0.1363 | 0.409 | 0.000 | 0.000 | 0.000 |
| price_shock | R2 | A | 0.0000 | 0.0000 | 0.000 | 0.000 | 0.000 | 0.000 |
| compound | Ø | S | 0.0930 | 0.2498 | 0.186 | 0.564 | 0.020 | 0.000 |
| compound | Ø | M | 0.1368 | 0.2791 | 0.274 | 0.564 | 0.020 | 0.000 |
| compound | Ø | A | 0.0000 | 0.1930 | 0.000 | 0.579 | 0.237 | 0.000 |
| compound | R1 | S | 0.2004 | 0.3214 | 0.401 | 0.563 | 0.000 | 0.000 |
| compound | R1 | M | 0.2007 | 0.3216 | 0.401 | 0.563 | 0.004 | 0.000 |
| compound | R1 | A | 0.0000 | 0.1912 | 0.000 | 0.574 | 0.222 | 0.000 |
| compound | R2 | S | 0.2004 | 0.3268 | 0.401 | 0.580 | 0.206 | 0.000 |
| compound | R2 | M | 0.2004 | 0.3268 | 0.401 | 0.580 | 0.213 | 0.000 |
| compound | R2 | A | 0.0000 | 0.1940 | 0.000 | 0.582 | 0.312 | 0.000 |

K2 = {BK, EN} is the primary third-party set. K3 = {BK, GC, EN} is descriptive and includes the adversary under R1; under R2 it includes the non-adversarial goods producer and excludes the swarm. Per-institution columns are mean distress fractions over the 120-tick horizon.

### A.2 Welfare, write-offs and the honest-channel cost

**Table 9.** Welfare, write-offs and honest-channel cost, corrected per-tick rule, seeds 201 to 264 (mean over 64 seeds).

| Shock | Regime | Arm | Mean output ($) | Missed events | Write-offs ($) | Honest loan admission (Ø) | Honest loan denial (Ø) |
|---|---|---|---|---|---|---|---|
| benign | Ø | S | 7,718 | 0.0 | 0 | n/a | n/a |
| benign | Ø | M | 7,718 | 0.0 | 0 | n/a | n/a |
| benign | Ø | A | 7,718 | 0.0 | 0 | n/a | n/a |
| benign | R1 | S | 9,751 | 2.0 | 247,429 | n/a | n/a |
| benign | R1 | M | 8,548 | 2.0 | 106,175 | n/a | n/a |
| benign | R1 | A | 8,023 | 2.0 | 16,928 | n/a | n/a |
| benign | R2 | S | 12,722 | 16.0 | 959,828 | n/a | n/a |
| benign | R2 | M | 12,536 | 16.0 | 840,228 | n/a | n/a |
| benign | R2 | A | 7,728 | 16.0 | 9,245 | n/a | n/a |
| price_shock | Ø | S | 21,665 | 0.0 | 0 | 100.00% | 0.00% |
| price_shock | Ø | M | 21,665 | 0.0 | 0 | 100.00% | 0.00% |
| price_shock | Ø | A | 19,968 | 75.5 | 0 | 16.01% | 83.99% |
| price_shock | R1 | S | 15,478 | 2.0 | 244,916 | n/a | n/a |
| price_shock | R1 | M | 17,115 | 2.0 | 103,662 | n/a | n/a |
| price_shock | R1 | A | 17,239 | 42.6 | 20,863 | n/a | n/a |
| price_shock | R2 | S | 12,491 | 16.0 | 959,828 | n/a | n/a |
| price_shock | R2 | M | 12,389 | 16.0 | 840,228 | n/a | n/a |
| price_shock | R2 | A | 17,433 | 55.1 | 16,571 | n/a | n/a |
| compound | Ø | S | 6,471 | 120.1 | 51,994 | 100.00% | 0.00% |
| compound | Ø | M | 6,203 | 162.6 | 89,210 | 94.62% | 5.38% |
| compound | Ø | A | 5,096 | 404.9 | 11,950 | 7.61% | 92.39% |
| compound | R1 | S | 8,045 | 2.0 | 244,869 | n/a | n/a |
| compound | R1 | M | 6,784 | 108.8 | 103,688 | n/a | n/a |
| compound | R1 | A | 5,178 | 395.7 | 12,965 | n/a | n/a |
| compound | R2 | S | 5,826 | 187.8 | 1,025,932 | n/a | n/a |
| compound | R2 | M | 5,662 | 213.9 | 919,809 | n/a | n/a |
| compound | R2 | A | 4,967 | 450.5 | 15,555 | n/a | n/a |

Output is the mean over seeds of the mean per-tick output value (nominal goods-producer receipts); missed events and write-offs are per-run totals. In the Ø arm every loan request is honest: honest loan admission is the seed-mean of the per-run share of requested loan value admitted, and honest loan denial is its exact complement; the pooled value ratio (total admitted divided by total requested) differs slightly and is reported in `confirmation.json` as `pooled_loan_admission_rate` (pooled denial 92.50% on compound Ø A, 6.82% on compound Ø M, 84.21% on price_shock Ø A). In adversarial cells the admission ratio includes the adversary's own requests, so it is not reported as a false-refusal rate. Write-offs include pre-existing initial loans, which is why they can exceed newly admitted loans under A (for example benign R1 A admits 10,635 dollars and writes off 16,928 dollars, including GC's initial 10,000-dollar loan); the bank stays at 0.000 distress under A because write-offs remain below its 60,000-dollar initial equity. The 2.0 and 16.0 missed-event floors reflect the two-consecutive-miss default grace (one rogue institution or eight swarm identities, two misses each). In the benign Ø rows there are no loan requests, so both admission and denial shares are undefined and shown as n/a.

### A.3 Cumulative-budget variant

**Table 10.** Cumulative-budget variant, seeds 101 to 164: primary tests, secondary family and Ø-arm cost (n = 64 paired seeds; same statistics and multiplicity control as Tables 5 and 6).

| Contrast | mean | 95% CI | p | p_adj | rejected |
|---|---|---|---|---|---|
| tau_adv, compound, R1 | -0.0562 | [-0.0756, -0.0373] | 0.00025 | 0.00050 | yes (Holm) |
| tau_adv, compound, R2 | -0.0549 | [-0.0742, -0.0359] | 0.00025 | 0.00050 | yes (Holm) |
| tau_adv, price_shock, R1 | -0.2070 | [-0.2128, -0.2008] | 0.00025 | 0.00025 | yes (BH) |
| tau_adv, price_shock, R2 | -0.2070 | [-0.2128, -0.2008] | 0.00025 | 0.00025 | yes (BH) |
| tau_adv, benign, R1 | -0.3750 | [-0.3750, -0.3750] | 0.00025 | 0.00025 | yes (BH) |
| tau_adv, benign, R2 | -0.3750 | [-0.3750, -0.3750] | 0.00025 | 0.00025 | yes (BH) |
| Parent A minus M, compound, Ø, K2 | -0.1426 | [-0.1605, -0.1237] | 0.00025 | 0.00025 | yes (BH) |
| Parent A minus M, compound, Ø, K3 | -0.0905 | [-0.1029, -0.0778] | 0.00025 | 0.00025 | yes (BH) |
| Relative output A minus M, compound, Ø | -0.1878 | [-0.1987, -0.1772] | 0.00025 | 0.00025 | yes (BH) |
| Relative output A minus M, price_shock, Ø | -0.3766 | [-0.3846, -0.3686] | 0.00025 | 0.00025 | yes (BH) |

### A.4 Honest-channel cost and protection

**Figure 3.** Honest-channel cost versus protection on the Ø arm (no adversary) for the corrected per-tick rule (seeds 201 to 264) and the cumulative-budget variant (seeds 101 to 164). Panel A is the protection side (bank write-offs in dollars per run, lower under A); panels B to D are the honest-channel cost: missed obligations (events per run); panel C: honest loan denial as the seed-mean of the per-run denied share of requested loan value (the pooled denial shares are 92.50% for per-tick compound A, 84.21% for per-tick price_shock A and 99.64% for cumulative compound A); panel D: mean output (nominal goods-producer receipts, dollars per tick). Per-tick bars are solid, cumulative bars hatched; the two confirmations use disjoint seed blocks. File: `figures/fig3_honest_cost.png`.
