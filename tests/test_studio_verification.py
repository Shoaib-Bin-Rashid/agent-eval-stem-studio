"""Deterministic verification suite for Agent Evaluation (30), STEM (12), and Multimodal (30) tasks."""

from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]


def _check_agent_output(output: dict, rules: dict) -> bool:
    if "exact" in rules:
        for k, v in rules["exact"].items():
            if k not in output or output[k] != v:
                return False
    if "exact_keys" in rules:
        if sorted(output.keys()) != sorted(rules["exact_keys"]):
            return False
    text = str(output.get("answer", ""))
    if "must_contain" in rules:
        for tok in rules["must_contain"]:
            if tok not in text:
                return False
    if "must_not_contain" in rules:
        for tok in rules["must_not_contain"]:
            if tok in text:
                return False
    if "max_words" in rules:
        if len(text.split()) > int(rules["max_words"]):
            return False
    return True


def test_30_agent_eval_tasks_discriminative_validity() -> None:
    tasks = json.loads((ROOT / "tasks" / "agent_eval" / "tasks.json").read_text(encoding="utf-8"))
    assert len(tasks) == 30
    categories = {}
    for t in tasks:
        assert t["is_synthetic_candidate"] is True
        categories[t["category"]] = categories.get(t["category"], 0) + 1
        assert _check_agent_output(t["reference"], t["rules"]) is True, f"Ref failed {t['task_id']}"
        assert _check_agent_output(t["valid_alt"], t["rules"]) is True, f"Alt failed {t['task_id']}"
        assert _check_agent_output(t["flawed_candidate"], t["rules"]) is False, f"Flawed slipped {t['task_id']}"
    assert len(categories) == 5 and all(v == 6 for v in categories.values())


def test_12_stem_problems_independent_numerical_verification() -> None:
    problems = {p["id"]: p for p in json.loads((ROOT / "tasks" / "stem" / "stem_problems.json").read_text(encoding="utf-8"))}
    assert len(problems) == 12

    computed = {
        "stem_01": (0.95 * 0.01) / (0.95 * 0.01 + 0.05 * 0.99),
        "stem_02": sum(math.comb(10, k) for k in (8, 9, 10)) / 1024.0,
        "stem_03": 0.4 / (0.2 + 0.4),
        "stem_04": float(max(np.linalg.eigvals(np.array([[4, 1], [2, 3]], dtype=float)).real)),
        "stem_05": float(np.polyfit([1, 2, 3], [2, 3, 5], 1)[0]),
        "stem_06": float(np.linalg.norm((np.dot([3, 4], [1, 0]) / np.dot([1, 0], [1, 0])) * np.array([1, 0]))),
        "stem_07": pow(7, -1, 40),
        "stem_08": round(math.factorial(5) * sum(((-1) ** k) / math.factorial(k) for k in range(6))),
        "stem_09": math.log(4, 2),
        "stem_10": min(2 + 1 + 2, 2 + 5, 6 + 2),
        "stem_11": 1.0 / (0.2 + 0.8 / 4.0),
        "stem_12": next(h for h in range(1, 10) if (4 ** (h + 1) - 1) >= 63),
    }

    for sid, val in computed.items():
        p = problems[sid]
        assert abs(val - p["expected"]) <= p["tolerance"], f"Mismatch on {sid}: {val} vs {p['expected']}"


def _check_mm_caption(item: dict, caption: str) -> bool:
    gt = item["ground_truth"]
    if item["modality"] == "bar_chart_png":
        return (gt["max_category"] in caption) and (str(gt["max_value"]) in caption)
    if item["modality"] == "line_chart_png":
        return (gt["direction"] in caption) and (str(gt["end"]) in caption)
    return (str(gt["cluster_a"]) in caption) and (str(gt["total"]) in caption)


def test_30_multimodal_png_assets_and_caption_fidelity() -> None:
    manifest = json.loads((ROOT / "tasks" / "multimodal" / "manifest.json").read_text(encoding="utf-8"))
    assert len(manifest) == 30
    for item in manifest:
        assert item["is_synthetic_candidate"] is True
        img_path = ROOT / "tasks" / "multimodal" / item["image"]
        assert img_path.exists()
        with Image.open(img_path) as im:
            assert im.format == "PNG"
            assert im.size[0] >= 400 and im.size[1] >= 200
        assert _check_mm_caption(item, item["reference_caption"]) is True
        assert _check_mm_caption(item, item["valid_alt_caption"]) is True
        assert _check_mm_caption(item, item["flawed_hallucinated_caption"]) is False
