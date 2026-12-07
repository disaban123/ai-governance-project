# AI Governance Policy

## 1. Purpose and Scope
This policy establishes mandatory security, privacy, accountability, and human oversight controls for the AI Customer Support Assistant (`ai-governance-project`). It applies to all application code, automated pipelines, and personnel maintaining or operating the system.

## 2. Data Privacy and PII Protection
- **Data Minimization:** Raw Personally Identifiable Information (PII), including email addresses and phone numbers, must never be transmitted to external AI models or stored in unmasked form.
- **Automated Masking:** All incoming user prompts must pass through `app/privacy.py` (`mask_pii`) to replace emails with `[EMAIL]` and phone numbers with `[PHONE]` prior to inference.

## 3. Human Oversight (Human-in-the-Loop)
- **High-Risk Triggers:** Requests involving financial commitments, credit/loans, refunds, chargebacks, or irreversible account changes (e.g., account deletion, subscription cancellation) must not be resolved autonomously by AI.
- **Escalation Workflow:** `app/human_review.py` (`evaluate_human_oversight`) intercepts high-risk intents and assigns the status `PENDING REVIEW`, routing the case to a qualified human operator.

## 4. Audit Logging and Accountability
- **Event Traceability:** All governance-relevant lifecycle events (`USER_REQUEST_RECEIVED`, `PII_MASKING_TRIGGERED`, `HUMAN_REVIEW_REQUESTED`, `AI_RESPONSE_GENERATED`, `GOVERNANCE_CONTROL_TRIGGERED`) must be recorded in structured JSONL format via `app/audit_logger.py`.
- **Log Hygiene:** Audit logs must never contain raw prompts, passwords, API keys, tokens, emails, or phone numbers.

## 5. Risk Management
- Identified AI risks, severity ratings, owners, and technical mitigations are tracked in `governance/risk-register.csv` and reviewed prior to every major release.

## 6. Continuous Compliance Verification
- Every `push` and `pull_request` to `main` must pass automated verification in `.github/workflows/governance-checks.yml`, validating governance documentation, risk register integrity, and the automated `pytest` control suite.