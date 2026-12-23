from response_eval_lab.evaluator import (
    DimensionScores,
    ErrorCategory,
    PairwiseEvalRecord,
    check_ranking_consistency,
    cohens_kappa,
    reference_token_overlap,
    summarize_error_taxonomy,
)


def test_pairwise_ranking_consistency_and_reference_overlap():
    rec = PairwiseEvalRecord(
        task_id="resp_01",
        prompt="Explain why constant-time comparison prevents HMAC timing attacks.",
        reference_answer="Constant-time comparison checks every byte regardless of mismatch index.",
        response_a="Constant-time comparison checks every byte regardless of mismatch index.",
        response_b="Use == because Python strings are fast.",
        scores_a=DimensionScores(5, 5, 5, 5),
        scores_b=DimensionScores(2, 1, 2, 3),
        preferred="A",
        primary_error_loser=ErrorCategory.FACTUAL_HALLUCINATION,
        reviewer_id="synthetic_calibration_fixture",
        human_reasoning="Response A states the byte-wise constant-time invariant; B recommends vulnerable ==.",
        is_human_authored=False,
    )
    assert check_ranking_consistency(rec) is True
    assert reference_token_overlap(rec.response_a, rec.reference_answer) > reference_token_overlap(
        rec.response_b, rec.reference_answer
    )
    tax = summarize_error_taxonomy([rec])
    assert tax["factual_hallucination"] == 1


def test_cohens_kappa_perfect_and_partial_agreement():
    assert cohens_kappa(["A", "B", "A", "TIE"], ["A", "B", "A", "TIE"]) == 1.0
    k = cohens_kappa(["A", "A", "B", "B"], ["A", "B", "B", "B"])
    assert 0.0 < k < 1.0
