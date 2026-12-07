import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Optional

DEFAULT_LOG_PATH = Path("logs/audit.log")

ALLOWED_EVENTS = {
    "USER_REQUEST_RECEIVED",
    "PII_MASKING_TRIGGERED",
    "HUMAN_REVIEW_REQUESTED",
    "AI_RESPONSE_GENERATED",
    "GOVERNANCE_CONTROL_TRIGGERED",
}

FORBIDDEN_KEYS = {"password", "api_key", "apikey", "token", "secret", "email", "phone", "raw_text"}


def _sanitize_metadata(metadata: Optional[Dict[str, Any]]) -> Dict[str, Any]:
    if not metadata:
        return {}
    clean: Dict[str, Any] = {}
    for key, value in metadata.items():
        if key.lower() in FORBIDDEN_KEYS:
            continue
        clean[key] = value
    return clean


def log_event(
    event_type: str,
    metadata: Optional[Dict[str, Any]] = None,
    log_path: Path | str = DEFAULT_LOG_PATH,
) -> Dict[str, Any]:
    """
    Записывает событие аудита в JSONL-файл и возвращает запись события.
    """
    target_path = Path(log_path)
    target_path.parent.mkdir(parents=True, exist_ok=True)

    record = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "event_type": event_type,
        "metadata": _sanitize_metadata(metadata),
    }

    with target_path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")

    return record