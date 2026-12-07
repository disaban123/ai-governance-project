from app.privacy import mask_pii


def test_mask_pii_masks_email_and_phone():
    text = "Contact me at student@example.com or +7 701 123 45 67 for details."
    masked, stats = mask_pii(text)

    assert "student@example.com" not in masked
    assert "+7 701 123 45 67" not in masked
    assert "[EMAIL]" in masked
    assert "[PHONE]" in masked
    assert stats["emails_masked"] == 1
    assert stats["phones_masked"] == 1
    assert stats["total_masked"] == 2


def test_mask_pii_preserves_clean_text():
    text = "How do I reset my application theme?"
    masked, stats = mask_pii(text)

    assert masked == text
    assert stats["total_masked"] == 0