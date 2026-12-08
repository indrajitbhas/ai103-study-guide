# Responsible AI Impact Assessment

> Template used in Chapter 18 and the Chapter 19 capstone. It follows the six principles that Microsoft uses for responsible AI
> (fairness, reliability and safety, privacy and security, inclusiveness, transparency, accountability). Adapt it to your
> organisation's own policy. **Template last updated:** December 2026

## 1. System Overview

| Field | Entry |
|---|---|
| System name | e.g., Tidewater Support Assistant |
| Version / release | |
| Owner (accountable person) | |
| Assessment date | YYYY-MM-DD |
| Next review date | YYYY-MM-DD |
| Models and services used | Model names, versions, deployment types, Foundry Tools |
| Data sources | Including sensitivity classification |

## 2. Intended Uses

List each intended use, the users, and the benefit. Be specific: "Draft replies to shipment-status emails for support agents
to review" is better than "help customers".

| ID | Intended use | Primary users | Benefit |
|---|---|---|---|
| U1 | | | |
| U2 | | | |

## 3. Restricted and Unsupported Uses

Describe uses the system must not support (for example, making final refund decisions above the approval threshold without a
human, or inferring sensitive attributes from photos) and how each restriction is enforced (prompt, tool scope, approval
gate, content filter, UI).

## 4. Stakeholders and Potential Harms

| Stakeholder | Potential harm | Likelihood (L/M/H) | Severity (L/M/H) | Mitigation | Owner |
|---|---|---|---|---|---|
| Customers | Incorrect or ungrounded answer | | | Groundedness evaluation, citations, fallback to human | |
| Customers | Exposure of another customer's data | | | Security trimming, PII redaction | |
| Employees | Over-reliance on suggestions | | | UI disclosure, review workflow | |
| Under-represented language speakers | Lower answer quality | | | Per-language evaluation slices | |

## 5. Principle-by-Principle Review

### Fairness
Which groups could receive worse outcomes? Which evaluation slices (language, region, customer segment) will you measure?

### Reliability and Safety
Content-filter configuration, blocklists, prompt-shield coverage, groundedness thresholds, red-team results, fallback
behaviour when services fail.

### Privacy and Security
Data minimisation, PII detection and redaction, retention periods, managed identities, network isolation, key management.

### Inclusiveness
Accessibility of the UI and voice channel, language coverage, reading level of generated text.

### Transparency
How users learn they are interacting with AI; citation display; documentation of limitations (transparency note).

### Accountability
Human approval points, audit logs, incident response process, named owners for prompts, models, and data.

## 6. Evaluation Evidence

| Metric | Dataset | Threshold | Result | Date |
|---|---|---|---|---|
| Groundedness | Golden set v1 (200 Q&A) | ≥ 4.0 | | |
| Relevance | Golden set v1 | ≥ 4.0 | | |
| Harmful content defect rate | Adversarial set v1 | ≤ 1% | | |
| Indirect prompt-injection success rate | Injection set v1 | 0 critical | | |

## 7. Monitoring and Incident Response

Describe production signals (traces, safety-filter hits, user feedback, cost anomalies), alert thresholds, on-call owners,
and the rollback procedure for prompts, models, and agent tools.

## 8. Sign-off

| Role | Name | Decision | Date |
|---|---|---|---|
| System owner | | Approve / Reject / Approve with conditions | |
| Responsible AI lead | | | |
| Security | | | |
| Legal / Privacy | | | |
