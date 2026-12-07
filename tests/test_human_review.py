from app.human_review import (
    REVIEW_STATUS_APPROVED_AI,
    REVIEW_STATUS_PENDING,
    evaluate_human_oversight,
)


def test_high_risk_request_triggers_pending_review():
    result = evaluate_human_oversight("I want a full refund and chargeback on my order.")

    assert result["requires_human_review"] is True
    assert result["status"] == REVIEW_STATUS_PENDING
    assert "refund" in result["matched_triggers"]


def test_low_risk_request_allows_ai():
    result = evaluate_human_oversight("What are your working hours on Monday?")

    assert result["requires_human_review"] is False
    assert result["status"] == REVIEW_STATUS_APPROVED_AI
    assert result["matched_triggers"] == []