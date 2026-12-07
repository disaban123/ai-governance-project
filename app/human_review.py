from typing import Dict, List

REVIEW_STATUS_PENDING = "PENDING REVIEW"
REVIEW_STATUS_APPROVED_AI = "AI_ALLOWED"

DEFAULT_REVIEW_KEYWORDS: List[str] = [
    "loan",
    "credit",
    "mortgage",
    "refund",
    "chargeback",
    "delete account",
    "cancel subscription",
    "кредит",
    "займ",
    "возврат средств",
    "удалить аккаунт",
]


def evaluate_human_oversight(
    text: str, keywords: List[str] | None = None
) -> Dict[str, object]:
    """
    Определяет, нужно ли отправить запрос на проверку человеком.
    """
    active_keywords = keywords if keywords is not None else DEFAULT_REVIEW_KEYWORDS
    normalized = (text or "").lower()

    matched = [kw for kw in active_keywords if kw.lower() in normalized]

    if matched:
        return {
            "requires_human_review": True,
            "status": REVIEW_STATUS_PENDING,
            "matched_triggers": matched,
            "message": "This request requires human review.",
        }

    return {
        "requires_human_review": False,
        "status": REVIEW_STATUS_APPROVED_AI,
        "matched_triggers": [],
        "message": None,
    }