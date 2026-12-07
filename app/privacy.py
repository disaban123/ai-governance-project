import re
from typing import Dict, Tuple

EMAIL_PATTERN = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
# Поддерживает международные форматы вроде +123456789, +7 701 123 45 67 и локальные 8-701-123-45-67
PHONE_PATTERN = re.compile(r"(?<!\w)(?:\+?\d[\d\s\-()]{6,}\d)(?!\w)")


def mask_pii(text: str) -> Tuple[str, Dict[str, int]]:
    """
    Обнаруживает и маскирует PII (email и номера телефонов) в тексте.
    Возвращает (masked_text, stats).
    """
    if not text:
        return text, {"emails_masked": 0, "phones_masked": 0, "total_masked": 0}

    masked_text, email_count = EMAIL_PATTERN.subn("[EMAIL]", text)
    masked_text, phone_count = PHONE_PATTERN.subn("[PHONE]", masked_text)

    stats = {
        "emails_masked": email_count,
        "phones_masked": phone_count,
        "total_masked": email_count + phone_count,
    }
    return masked_text, stats