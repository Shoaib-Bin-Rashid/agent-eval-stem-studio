# AI Response Evaluation & Human Review Lab

Extension of `agent-eval-stem-studio` implementing structured pairwise AI response evaluation:

1. **Pairwise Response Ranking & Reference Comparison:** `DimensionScores` (`instruction_following`, `factual_accuracy`, `completeness`, `reasoning_clarity`), weighted scoring (`0.35` factual accuracy, `0.30` instruction following), and `reference_token_overlap()`.
2. **Error Taxonomy Classification:** `ErrorCategory` (`factual_hallucination`, `instruction_violation`, `incomplete_answer`, `unsafe_or_ungrounded`, `style_or_clarity`).
3. **Reviewer Agreement & Consistency:** `check_ranking_consistency()` and `cohens_kappa()` for blind dual-reviewer calibration.
4. **Human-Authored Reasoning Workflow:** `PairwiseEvalRecord` requires non-empty `human_reasoning` and separates `is_human_authored=False` calibration/unit-test fixtures from `is_human_authored=True` real human reviews (`0` human reviews collected yet).
