# Local Free Model Execution Runbook — Agent Evaluation & STEM Studio (M1 8 GB RAM)

Use the same memory-safe single-model-at-a-time discipline documented in `codejudge-lab/docs/LOCAL_M1_8GB_MODEL_RUNBOOK.md`:

1. Load **only one** 4-bit `Q4_K_M` GGUF model (`1.5B`–`3B`, `<= 2.6 GB` RAM) via `/opt/homebrew/bin/llama-cli` (`-c 4096 -ngl 99 --temp 0.2`) or `ollama`.
2. Feed ONLY `turns` and `rubric` from `tasks/agent_eval/tasks.json` (excluding `reference`, `valid_alt`, and `flawed_candidate`) to capture genuine model responses with `prompt_sha256`, `response_sha256`, model name/version, and `is_synthetic_candidate: false`.
3. Grade genuine responses with `_check_agent_output()` in `tests/test_studio_verification.py` and save separate `results/genuine_agent_eval.jsonl` without overwriting the synthetic baseline harness.
4. For multimodal tasks (`tasks/multimodal/images/*.png`), run a compact local VLM (`Qwen2-VL-2B-Instruct-Q4_K_M` or `Moondream2`, `<= 2.5 GB`) sequentially and log exact caption accuracy separately from synthetic checks.
