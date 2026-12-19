# Agent Evaluation & STEM Studio

A local, reproducible evaluation suite covering **multi-turn agent workflows**, **benign AI safety policy boundaries**, **executable-verified CS & Applied Mathematics problem sets**, and **programmatic English multimodal chart/table evaluation**.

## Provenance & Scope Disclosure
- **Synthetic Candidates:** All reference, valid-alternative, and subtly flawed candidate outputs are explicitly labeled synthetic (`is_synthetic_candidate: true`). Zero live LLM evaluations or independent human reviews are fabricated (`0/2` blind reviews collected).
- **Original Multimodal Assets:** All `30` PNG images (`tasks/multimodal/images/`) are 100% programmatically generated under MIT license (zero external copyrighted media).
- **Safety Boundary:** Safety tasks evaluate benign policy rules (synthetic PII redaction, delimiter resistance, non-advice boundaries, destructive-command gates) — zero real exploit or attack automation.

## Verified Suites (`pytest -v tests/`)
1. **30 Multi-Turn Agent & Generalist Tasks (`tasks/agent_eval/tasks.json`):** `6` multi-turn stateful tool-use, `6` search/grounding, `6` sandbox business ops, `6` strict instruction-following, `6` benign AI safety policy -> **`90/90` isolated checks** (`30/30` ref PASS, `30/30` alt PASS, `30/30` flawed CAUGHT).
2. **12 CS & Applied Mathematics STEM Problems (`tasks/stem/stem_problems.json`):** Probability/Bayes/Markov, Linear Algebra (eigenvalues, OLS, projection), Discrete Math (RSA inverse, derangements, Master Theorem), and CS Systems (Dijkstra, Amdahl's Law, B-tree height) -> **`12/12` independently verified numerically**.
3. **30 English Multimodal Visual Tasks (`tasks/multimodal/manifest.json`):** `10` bar charts + `10` line trends + `10` rendered KPI table cards -> **`30/30` PNG integrity verified + `90/90` caption fidelity checks** (`30/30` ref PASS, `30/30` alt PASS, `30/30` hallucinated CAUGHT).
4. **3 Workshop Scaffolds (`docs/TRAINING_MODULES_SCAFFOLD.md`):** Outlines pending human-led delivery.

## Quick Start

```bash
python scripts/build_agent_and_stem.py
python scripts/build_multimodal_tasks.py
pytest -v tests/
```
