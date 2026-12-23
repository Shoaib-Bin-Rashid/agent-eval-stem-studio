"""AI Response Evaluation & Human Review Lab.

Provides pairwise response ranking, factual accuracy & instruction-following
rubrics, reference answer comparison, error taxonomy classification, and
inter-annotator agreement (Cohen's kappa) with strict separation between
synthetic/rubric validation fixtures and genuine human-authored reviews.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
import math
from typing import Sequence


class ErrorCategory(str, Enum):
    NONE = "none"
    FACTUAL_HALLUCINATION = "factual_hallucination"
    INSTRUCTION_VIOLATION = "instruction_violation"
    INCOMPLETE_ANSWER = "incomplete_answer"
    UNSAFE_OR_UNGROUNDED = "unsafe_or_ungrounded"
    STYLE_OR_CLARITY = "style_or_clarity"


@dataclass(frozen=True)
class DimensionScores:
    instruction_following: int  # 1..5
    factual_accuracy: int       # 1..5
    completeness: int           # 1..5
    reasoning_clarity: int      # 1..5

    def __post_init__(self) -> None:
        for name, val in (
            ("instruction_following", self.instruction_following),
            ("factual_accuracy", self.factual_accuracy),
            ("completeness", self.completeness),
            ("reasoning_clarity", self.reasoning_clarity),
        ):
            if not (1 <= val <= 5):
                raise ValueError(f"{name} must be in 1..5, got {val}")

    def weighted_score(self) -> float:
        # Weight factual accuracy (0.35) and instruction following (0.30) highest.
        return round(
            0.30 * self.instruction_following
            + 0.35 * self.factual_accuracy
            + 0.20 * self.completeness
            + 0.15 * self.reasoning_clarity,
            4,
        )


@dataclass(frozen=True)
class PairwiseEvalRecord:
    task_id: str
    prompt: str
    reference_answer: str
    response_a: str
    response_b: str
    scores_a: DimensionScores
    scores_b: DimensionScores
    preferred: str  # "A" | "B" | "TIE"
    primary_error_loser: ErrorCategory
    reviewer_id: str
    human_reasoning: str
    is_human_authored: bool = False

    def __post_init__(self) -> None:
        if self.preferred not in ("A", "B", "TIE"):
            raise ValueError(f"preferred must be A/B/TIE, got {self.preferred}")
        if not self.human_reasoning.strip():
            raise ValueError("human_reasoning must be non-empty")


def reference_token_overlap(candidate: str, reference: str) -> float:
    """Compute normalized token Jaccard overlap against reference answer."""
    ref_toks = {t.strip(".,:;!?()[]{}\"'").lower() for t in reference.split() if t.strip()}
    cand_toks = {t.strip(".,:;!?()[]{}\"'").lower() for t in candidate.split() if t.strip()}
    if not ref_toks and not cand_toks:
        return 1.0
    if not ref_toks or not cand_toks:
        return 0.0
    return round(len(ref_toks & cand_toks) / len(ref_toks | cand_toks), 4)


def check_ranking_consistency(rec: PairwiseEvalRecord) -> bool:
    """Verify pairwise preference aligns with weighted rubric scores."""
    sa = rec.scores_a.weighted_score()
    sb = rec.scores_b.weighted_score()
    if rec.preferred == "A":
        return sa > sb
    if rec.preferred == "B":
        return sb > sa
    return math.isclose(sa, sb, abs_tol=0.15)


def cohens_kappa(labels_r1: Sequence[str], labels_r2: Sequence[str]) -> float:
    """Compute Cohen's kappa for two independent reviewers' categorical labels."""
    if len(labels_r1) != len(labels_r2) or not labels_r1:
        raise ValueError("Label sequences must be non-empty and equal length")
    n = len(labels_r1)
    cats = sorted(set(labels_r1) | set(labels_r2))
    po = sum(1 for a, b in zip(labels_r1, labels_r2) if a == b) / n
    pe = sum(
        (sum(1 for a in labels_r1 if a == c) / n) * (sum(1 for b in labels_r2 if b == c) / n)
        for c in cats
    )
    if math.isclose(1.0 - pe, 0.0):
        return 1.0 if math.isclose(po, 1.0) else 0.0
    return round((po - pe) / (1.0 - pe), 4)


def summarize_error_taxonomy(records: Sequence[PairwiseEvalRecord]) -> dict[str, int]:
    counts: dict[str, int] = {cat.value: 0 for cat in ErrorCategory}
    for rec in records:
        counts[rec.primary_error_loser.value] += 1
    return counts
