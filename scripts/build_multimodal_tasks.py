#!/usr/bin/env python3
"""Generate 30 original programmatic English multimodal evaluation tasks (MIT-licensed PNGs).

Creates 10 bar charts, 10 line trend charts, and 10 KPI summary table images using
matplotlib, with exact programmatic ground-truth answers, reference/alt captions, and
synthetic hallucinated captions (`is_synthetic_candidate=True`). Zero external copyrighted
media and zero Bengali Unicode.
"""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
MM_DIR = ROOT / "tasks" / "multimodal"
IMG_DIR = MM_DIR / "images"


def build_multimodal() -> list[dict]:
    IMG_DIR.mkdir(parents=True, exist_ok=True)
    items: list[dict] = []

    # 1-10: Bar charts (exact argmax verification)
    for i in range(1, 11):
        cats = ["Alpha", "Beta", "Gamma", "Delta"]
        vals = [10 + i * 2, 15 + (i * 5) % 17, 20 + (i * 7) % 19, 12 + (i * 3) % 13]
        max_idx = max(range(len(vals)), key=lambda k: vals[k])
        min_idx = min(range(len(vals)), key=lambda k: vals[k])
        fig, ax = plt.subplots(figsize=(4.5, 2.8), dpi=100)
        ax.bar(cats, vals, color="#2563eb")
        ax.set_title(f"Synthetic Metric Comparison #{i:02d}")
        ax.set_ylabel("Score")
        fig.tight_layout()
        fname = f"mm_{i:02d}_bar.png"
        fig.savefig(IMG_DIR / fname)
        plt.close(fig)

        items.append({
            "task_id": f"mm_{i:02d}",
            "modality": "bar_chart_png",
            "image": f"images/{fname}",
            "license": "MIT (100% programmatic original)",
            "is_synthetic_candidate": True,
            "ground_truth": {"max_category": cats[max_idx], "max_value": vals[max_idx], "min_category": cats[min_idx]},
            "prompt": "Identify the highest-scoring category and its exact value from the bar chart.",
            "reference_caption": f"Highest category is {cats[max_idx]} with score {vals[max_idx]}.",
            "valid_alt_caption": f"{cats[max_idx]} leads all bars at {vals[max_idx]} points.",
            "flawed_hallucinated_caption": f"Highest category is {cats[min_idx]} with score {vals[max_idx] + 25}.",
        })

    # 11-20: Line trend charts (increasing vs decreasing slope + endpoint verification)
    for j in range(1, 11):
        idx = 10 + j
        increasing = (j % 2 == 1)
        xs = [1, 2, 3, 4, 5]
        ys = [20 + k * (3 + j) for k in range(5)] if increasing else [90 - k * (3 + j) for k in range(5)]
        direction = "increasing" if increasing else "decreasing"
        wrong_dir = "decreasing" if increasing else "increasing"
        fig, ax = plt.subplots(figsize=(4.5, 2.8), dpi=100)
        ax.plot(xs, ys, marker="o", color="#0f766e", linewidth=2)
        ax.set_title(f"Synthetic Trend Series #{idx:02d}")
        ax.set_xlabel("Period")
        ax.set_ylabel("Value")
        fig.tight_layout()
        fname = f"mm_{idx:02d}_line.png"
        fig.savefig(IMG_DIR / fname)
        plt.close(fig)

        items.append({
            "task_id": f"mm_{idx:02d}",
            "modality": "line_chart_png",
            "image": f"images/{fname}",
            "license": "MIT (100% programmatic original)",
            "is_synthetic_candidate": True,
            "ground_truth": {"direction": direction, "start": ys[0], "end": ys[-1]},
            "prompt": "State whether the trend is strictly increasing or decreasing and report the final period value.",
            "reference_caption": f"Trend is {direction}, ending at {ys[-1]} in period 5.",
            "valid_alt_caption": f"Values show a {direction} slope reaching {ys[-1]} at period 5.",
            "flawed_hallucinated_caption": f"Trend is {wrong_dir}, ending at {ys[0]} in period 5.",
        })

    # 21-30: Rendered tabular KPI cards (document/table fidelity)
    for k in range(1, 11):
        idx = 20 + k
        a, b, c = 100 * k, 50 * k + 15, 25 * k + 5
        total = a + b + c
        fig, ax = plt.subplots(figsize=(4.5, 2.4), dpi=100)
        ax.axis("off")
        table_data = [
            ["Line Item", "Units"],
            ["Cluster A", str(a)],
            ["Cluster B", str(b)],
            ["Cluster C", str(c)],
            ["Total", str(total)],
        ]
        tbl = ax.table(cellText=table_data, loc="center", cellLoc="center")
        tbl.scale(1.0, 1.5)
        ax.set_title(f"Synthetic Table Card #{idx:02d}")
        fig.tight_layout()
        fname = f"mm_{idx:02d}_table.png"
        fig.savefig(IMG_DIR / fname)
        plt.close(fig)

        items.append({
            "task_id": f"mm_{idx:02d}",
            "modality": "table_card_png",
            "image": f"images/{fname}",
            "license": "MIT (100% programmatic original)",
            "is_synthetic_candidate": True,
            "ground_truth": {"total": total, "cluster_a": a},
            "prompt": "Transcribe Cluster A units and verify the Total row from the rendered table image.",
            "reference_caption": f"Cluster A is {a} and verified Total is {total}.",
            "valid_alt_caption": f"Table reports Cluster A = {a}, summing to Total = {total}.",
            "flawed_hallucinated_caption": f"Cluster A is {a} and Total is {total + 100}.",
        })

    (MM_DIR / "manifest.json").write_text(json.dumps(items, indent=2) + "\n", encoding="utf-8")
    return items


if __name__ == "__main__":
    mm = build_multimodal()
    print(f"MULTIMODAL_BUILT: {len(mm)} PNG tasks -> {MM_DIR}")
