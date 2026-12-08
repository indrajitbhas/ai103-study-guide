# ADR-NNN: <Short Decision Title>

> Architecture Decision Record template used in Chapters 1, 4, 11, 19, and 20.
> **Template last updated:** December 2026

| Field | Value |
|---|---|
| Status | Proposed / Accepted / Superseded by ADR-NNN / Deprecated |
| Date of decision | YYYY-MM-DD |
| Decision owner | Name, role |
| Reviewers | Names, roles |
| Related exam skill(s) | e.g., "Choose a suitable model for each task" |
| Review-by date | YYYY-MM-DD (AI services change quickly; revisit at least every six months) |

## 1. Context

Describe the business need, the constraints (cost, latency, security, data residency, team skills), and the facts that make a
decision necessary now. Reference the requirement IDs from the case-study brief.

*Example:* "The support assistant must answer policy questions in English, Spanish, and Portuguese with p95 latency below
6 seconds and a pilot budget of USD 6,000 per month (NFR-Latency, NFR-Cost)."

## 2. Decision

State the decision in one or two sentences, in the active voice.

*Example:* "We will use a general-purpose chat model deployed as a Global Standard deployment for answer generation, and a
small language model for intent classification."

## 3. Options Considered

| Option | Pros | Cons | Estimated monthly cost | Meets constraints? |
|---|---|---|---|---|
| A. | | | | Yes / No / Partly |
| B. | | | | |
| C. | | | | |

## 4. Rationale

Explain why the chosen option wins. Cite evaluation results, benchmarks you ran, quotas, pricing pages (with the date you
checked them), and security requirements.

## 5. Consequences

- **Positive:** what becomes easier.
- **Negative:** what becomes harder, including technical debt and lock-in.
- **Risks and mitigations:** each risk with an owner and a mitigation.

## 6. Responsible AI Considerations

Note fairness, reliability and safety, privacy and security, inclusiveness, transparency, and accountability impacts. Link to
the impact assessment (`rai-impact-assessment.md`).

## 7. Validation

How will you know the decision was right? List metrics, evaluation datasets, thresholds, and the date of the first review.

## 8. References

- Official documentation page(s) consulted, with access date
- Internal evaluation reports
- Related ADRs
