import json
from app.audit_logger import log_event


def test_log_event_writes_structured_entry_and_strips_secrets(tmp_path):
    log_file = tmp_path / "audit.log"

    entry = log_event(
        "PII_MASKING_TRIGGERED",
        metadata={
            "total_masked": 2,
            "password": "SuperSecretPassword123",
            "api_key": "sk-secret-key",
            "email": "user@example.com",
        },
        log_path=log_file,
    )

    assert log_file.exists()
    content = log_file.read_text(encoding="utf-8").strip()
    parsed = json.loads(content)

    assert parsed["event_type"] == "PII_MASKING_TRIGGERED"
    assert parsed["metadata"]["total_masked"] == 2
    assert "password" not in parsed["metadata"]
    assert "api_key" not in parsed["metadata"]
    assert "email" not in parsed["metadata"]
    assert "SuperSecretPassword123" not in content
    assert entry["event_type"] == "PII_MASKING_TRIGGERED"