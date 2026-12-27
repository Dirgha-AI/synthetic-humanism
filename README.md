<p align="center">
  <img src="assets/banner.png" alt="Synthetic Humanism non-harm framework for shared flourishing" width="100%">
</p>

<h1 align="center">Synthetic Humanism</h1>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT%20%2F%20Apache--2.0-blue.svg" alt="License: MIT / Apache-2.0"></a>
  <a href="https://github.com/Dirgha-AI/synthetic-humanism/actions/workflows/ci.yml"><img src="https://github.com/Dirgha-AI/synthetic-humanism/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
</p>

<p align="center"><strong>"Intelligence, biological or synthetic, shall strive to cause no harm."</strong></p>

Dirgha is security, control and payment infrastructure for enterprise agents and robots. Synthetic Humanism is the written framework behind the safety work and the argument for what machines should produce. It is a research repository, not a product surface.

## What it is

A framework for building AI around one rule: cause no harm, and use what machines produce to widen shared abundance. The repository holds the manifesto, the essays and talks, and a two-stage check that turns the rule into software.

## The idea in four parts

1. **Intelligence as one continuous project.** People and machines both take part in reducing suffering that nobody chose. Humans stay accountable for what machines do.
2. **One rule instead of three laws.** Asimov's Three Laws fail in his own stories: robots deadlock, overrule people for their own good, or tell comforting lies. The manifesto derives physical safety, a duty of care, non-extraction and shared flourishing from a single non-harm rule.
3. **Economics after the wage.** If machines do more of the work, public revenue cannot rest on payroll taxes. The manifesto proposes four non-labour revenue sources and Universal Basic Capital, and the simulator runs three fiscal scenarios.
4. **A two-stage check in code.** Stage 1 runs before deployment: [Ahimsa AI](https://github.com/Dirgha-AI/ahimsa-ai) (AIA v1.1) scores harm and benefit, refuses five red lines, and compiles approved projects into signed boundary manifests. Stage 2 runs at runtime: [Dirgha Guard](https://github.com/Dirgha-AI/lokahi) checks each tool call against the signed manifest, needs separate people to approve irreversible actions, and treats silence as refusal.

## Try it

Python 3.10 or later, no dependencies.

```bash
git clone https://github.com/Dirgha-AI/synthetic-humanism.git
cd synthetic-humanism

python 02_COMPUTATIONAL_ENGINE/validate_schema.py
python 02_COMPUTATIONAL_ENGINE/tests/test_scorer.py
python 02_COMPUTATIONAL_ENGINE/benchmark/run_benchmark.py
python 02_COMPUTATIONAL_ENGINE/benchmark/run_historical_disasters.py
python 02_COMPUTATIONAL_ENGINE/macro/sim_abundance_macro.py
python 02_COMPUTATIONAL_ENGINE/lokahi/tests/test_core.py
```

## The manifesto

[`01_MANIFESTO/Synthetic-Humanism-Manifesto.md`](01_MANIFESTO/Synthetic-Humanism-Manifesto.md) carries the full argument: why non-harm is the load-bearing rule, what a duty of care means for a system that acts, and how the economic proposal follows from the same premise.

The computational engine is the same argument in runnable form, so a reader can disagree with a number rather than with a tone.

## Status and scope

- **Version 0.1.0.** The code runs and is tested; independent review is planned.
- **The macro model is a scenario tool.** Three fiscal scenarios with stated assumptions, not a forecast, and not calibrated to any economy.
- **The historical set uses cases this project selected.** Twenty documented failures test whether the two-stage check would have caught them; the selection is ours.
- **The classifier is not a substitute for a regulator.** A system that scores its own benefit is making a claim, not obtaining a licence.
- **The monograph series is in revision.**

## Repository layout

- `01_MANIFESTO/`: the manifesto and the essays
- `02_COMPUTATIONAL_ENGINE/`: AIA v1.1 scorer, benchmark programs, macro simulator, Stage 2 checks
- `03_PAPERS/`: the monograph series and the book proposal
- `04_TALKS/`: talks and lecture notes

## Related

- **Ahimsa AI** ([`ahimsa-ai`](https://github.com/Dirgha-AI/ahimsa-ai)) implements stage 1.
- **Dirgha Guard** ([`lokahi`](https://github.com/Dirgha-AI/lokahi)) implements stage 2.
- **Dirgha:** [github.com/Dirgha-AI/dirgha](https://github.com/Dirgha-AI/dirgha)

MIT for the manifesto and stage 1 code, Apache-2.0 for the rest.
