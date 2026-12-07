from typing import Callable, Dict
from app.audit_logger import log_event
from app.human_review import evaluate_human_oversight
from app.privacy import mask_pii


def default_ai_responder(prompt: str) -> str:
    return f"AI Assistant response to: {prompt}"


def process_customer_message(
    user_message: str,
    ai_fn: Callable[[str], str] = default_ai_responder,
) -> Dict[str, object]:
    log_event("USER_REQUEST_RECEIVED", {"message_length": len(user_message or "")})

    review_result = evaluate_human_oversight(user_message)
    if review_result["requires_human_review"]:
        log_event("GOVERNANCE_CONTROL_TRIGGERED", {"control": "human_oversight"})
        log_event(
            "HUMAN_REVIEW_REQUESTED",
            {
                "status": review_result["status"],
                "triggers_count": len(review_result["matched_triggers"]),  # type: ignore[arg-type]
            },
        )
        return {
            "status": review_result["status"],
            "response": review_result["message"],
        }

    sanitized_message, pii_stats = mask_pii(user_message)
    if pii_stats["total_masked"] > 0:
        log_event("GOVERNANCE_CONTROL_TRIGGERED", {"control": "pii_masking"})
        log_event("PII_MASKING_TRIGGERED", pii_stats)

    ai_response = ai_fn(sanitized_message)
    log_event("AI_RESPONSE_GENERATED", {"response_length": len(ai_response or "")})

    return {
        "status": "COMPLETED",
        "response": ai_response,
    }