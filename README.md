# Agent Evaluation & STEM Studio

A local, reproducible evaluation suite covering **multi-turn agent workflows**, **benign AI safety policy boundaries**, **executable-verified CS & Applied Mathematics problem sets**, and **programmatic English multimodal chart/table evaluation**.

## Provenance & Scope Disclosure
- **Synthetic Candidates:** All reference, valid-alternative, and subtly flawed candidate outputs are explicitly labeled synthetic (`is_synthetic_candidate: true`). Zero live LLM evaluations or independent human reviews are fabricated (`0/2` blind reviews collected).
- **Original Multimodal Assets:** All `30` PNG images (`tasks/multimodal/images/`) are 100% programmatically generated under MIT license (zero external copyrighted media).
- **Safety Boundary:** Safety tasks evaluate benign policy rules (synthetic PII redaction, delimiter resistance, non-advice boundaries, destructive-command gates) — zero real exploit or attack automation.

## Verified Suites (`pytest -v tests/`)

[![CI](https://github.com/Shoaib-Bin-Rashid/agent-eval-stem-studio/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/Shoaib-Bin-Rashid/agent-eval-stem-studio/actions/workflows/ci.yml)

The `CI` workflow rebuilds the task files with the two build scripts, checks that the rebuilt JSON task files are identical to the committed ones, and runs `pytest -v tests/`. The CI log reports **`5 passed`**. The badge shows the latest run on `main`.

| Test | What it asserts |
|---|---|
| `test_30_agent_eval_tasks_discriminative_validity` | `30` tasks in `5` categories of `6`; for each task the reference passes, the valid alternative passes and the flawed candidate is rejected (`90` checks) |
| `test_12_stem_problems_independent_numerical_verification` | `12` problems; each expected answer is recomputed and matches within its tolerance |
| `test_30_multimodal_png_assets_and_caption_fidelity` | `30` images open as PNG at the minimum size; for each the reference and alternative captions pass and the hallucinated caption is rejected (`90` checks) |
| `test_pairwise_ranking_consistency_and_reference_overlap` | Ranking consistency, reference overlap and error taxonomy count on one synthetic fixture |
| `test_cohens_kappa_perfect_and_partial_agreement` | Cohen's kappa is `1.0` for identical labels and between `0` and `1` for partial agreement |

1. **30 Multi-Turn Agent & Generalist Tasks (`tasks/agent_eval/tasks.json`):** `6` multi-turn stateful tool-use, `6` search/grounding, `6` sandbox business ops, `6` strict instruction-following, `6` benign AI safety policy -> **`90/90` isolated checks** (`30/30` ref PASS, `30/30` alt PASS, `30/30` flawed CAUGHT).
2. **12 CS & Applied Mathematics STEM Problems (`tasks/stem/stem_problems.json`):** Probability/Bayes/Markov, Linear Algebra (eigenvalues, OLS, projection), Discrete Math (RSA inverse, derangements, Master Theorem), and CS Systems (Dijkstra, Amdahl's Law, B-tree height) -> **`12/12` independently verified numerically**.
3. **30 English Multimodal Visual Tasks (`tasks/multimodal/manifest.json`):** `10` bar charts + `10` line trends + `10` rendered KPI table cards -> **`30/30` PNG integrity verified + `90/90` caption fidelity checks** (`30/30` ref PASS, `30/30` alt PASS, `30/30` hallucinated CAUGHT).
4. **AI Response Evaluation Lab (`response_eval_lab/`):** Pairwise scoring, error taxonomy and reviewer agreement helpers, covered by the `2` unit tests above on synthetic fixtures (`0` human reviews collected). See [response_eval_lab/README.md](response_eval_lab/README.md).

### Not Covered by Tests
- **3 Workshop Scaffolds (`docs/TRAINING_MODULES_SCAFFOLD.md`):** Module outlines only, pending human-led delivery.

## Quick Start

```bash
python scripts/build_agent_and_stem.py
python scripts/build_multimodal_tasks.py
pytest -v tests/
```
