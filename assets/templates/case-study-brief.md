# Case Study Brief: Tidewater Logistics

> **Last updated:** December 2026 · **Skills baseline:** AI-103 skills measured as of April 16, 2026
> Tidewater Logistics is a **fictional** company created for this book. All names, figures, and documents are invented.

## 1. Company Profile

| Attribute | Value |
|---|---|
| Industry | Regional and cross-border freight forwarding, warehousing, and last-mile delivery |
| Size | ~2,400 employees; 14 warehouses; 3 customer-support centres |
| Customers | 9,000 business shippers and ~250,000 consumer recipients per month |
| Languages | English, Spanish, Portuguese (support must answer in the customer's language) |
| Cloud | Existing Azure tenant with Microsoft Entra ID, Azure Storage, Azure SQL Database, and GitHub Enterprise |
| Regulatory context | Personal data of customers and drivers; financial data in claims; data must stay in an approved region |

## 2. Business Problem

Leadership has asked for *"an AI assistant that answers customers and speeds up claims."* Today:

- Support agents spend **~40%** of their time answering "Where is my shipment?" and policy questions found in a 600-page policy library.
- Damage claims take an average of **9 working days** because adjusters retype data from scanned delivery receipts and invoices and inspect photos manually.
- Warehouse supervisors receive call recordings and handwritten incident notes that nobody has time to analyse.

## 3. Stakeholders

| Role | Interest | Success signal |
|---|---|---|
| Head of Customer Experience | Faster, consistent answers | First-contact resolution up 15% |
| Claims Manager | Shorter claim cycle | Median cycle time ≤ 4 working days |
| CISO | No data leakage; least privilege | Zero critical findings in security review |
| Finance Controller | Predictable spend | Monthly AI spend within approved budget ±10% |
| Support agents and adjusters | Tools that help, not hinder | Adoption > 70% after 8 weeks |
| Responsible AI lead | Fair, transparent, accountable system | Impact assessment approved before production |

## 4. Functional Requirements

1. **Support assistant (RAG).** Answer policy and shipment questions with citations to the policy library; refuse out-of-scope requests; return structured JSON (intent, urgency, order number, draft reply) to the ticketing system.
2. **Claims agent.** Look up orders, read claim documents, assess damage photos, and propose a settlement; **refunds above USD 500 require human approval**.
3. **Document extraction.** Extract fields from delivery receipts, invoices, and customs forms into Azure SQL Database with confidence scores.
4. **Vision.** Classify damage photos (none / minor / severe) and read labels from package images; generate marketing visuals only with brand-safe controls.
5. **Text and speech.** Detect language, sentiment, and PII in emails; transcribe and summarise call recordings; offer a voice channel for drivers.

## 5. Non-Functional Requirements

| Category | Requirement |
|---|---|
| Latency | Support answers p95 < 6 s; voice turn latency < 1.5 s |
| Availability | 99.9% for the support assistant during business hours |
| Security | Keyless authentication (managed identities), private networking for production, document-level security trimming |
| Data residency | All customer data processed and stored in the approved Azure region |
| Cost | Pilot budget USD 6,000/month; production budget approved after pilot evaluation |
| Quality | Groundedness ≥ 4.0/5 and relevance ≥ 4.0/5 on the evaluation set before release |
| Safety | Content filters enabled; prompt-shield protection for user and document inputs; audit trail for agent actions |

## 6. Data Sources

| Source | Format | Volume | Sensitivity |
|---|---|---|---|
| Policy library | PDF, DOCX | ~600 pages, updated monthly | Internal |
| Shipment database | Azure SQL Database | 3 M rows | Confidential |
| Delivery receipts | Scanned PDF/JPEG | ~30,000/month | Confidential (PII) |
| Damage photos | JPEG/PNG | ~4,000/month | Confidential |
| Call recordings | WAV | ~1,500 hours/month | Confidential (PII) |
| Customer emails | Text/HTML | ~60,000/month | Confidential (PII) |

## 7. Constraints and Assumptions

- The team has four Python developers and one platform engineer; no dedicated data scientists.
- Fine-tuning is out of scope for the pilot unless evaluation shows prompt engineering and RAG are insufficient.
- All infrastructure must be deployable from code (Bicep or `azd`) through GitHub Actions.
- Assumption: model and service availability in the approved region will be confirmed in Chapter 2.

## 8. Deliverables by Chapter

| Chapter(s) | Deliverable |
|---|---|
| 1 | Task inventory, model-selection matrix, reference architecture, ADR-001 |
| 2–4 | Foundry environment, security baseline, capacity and cost model |
| 5–8 | Prompt library, retrieval index, RAG application, evaluation pipeline |
| 9–12 | Claims agent with tools, approvals, multi-agent workflow, observability dashboard |
| 13–16 | Vision, image-generation, text-analysis, and speech features |
| 17–18 | Extraction pipeline and responsible-AI impact assessment |
| 19 | Integrated capstone and architecture review |

## 9. Open Questions (for your first design review)

1. Which questions must the assistant **never** answer, and who owns that list?
2. What is the acceptable false-positive rate for damage classification before a human reviews every photo?
3. Is cross-region failover required, or is a documented recovery-time objective sufficient for the pilot?
4. Who approves prompt and model changes in production?
