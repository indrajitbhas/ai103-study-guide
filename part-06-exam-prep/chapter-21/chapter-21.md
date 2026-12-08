---
chapter: 21
title: "Practice Assessment and Remediation"
part: "Part VI — Prepare for the Exam"
exam_domains: ['Plan and manage an Azure AI solution (25–30%)', 'Implement generative AI and agentic solutions (30–35%)', 'Implement computer vision solutions (10–15%)', 'Implement text analysis solutions (10–15%)', 'Implement information extraction solutions (10–15%)']
last_updated: "December 2026"
skills_baseline: "April 16, 2026"
---

# Chapter 21: Practice Assessment and Remediation

> **Exam domain(s):** Plan and manage an Azure AI solution (25–30%); Implement generative AI and agentic solutions (30–35%); Implement computer vision solutions (10–15%); Implement text analysis solutions (10–15%); Implement information extraction solutions (10–15%)  
> **Skills baseline:** Microsoft AI-103 skills measured as of April 16, 2026  
> **Last updated:** December 2026

Practice under realistic conditions reveals what you know and what you only think you know. This chapter explains the exam format and timing strategy, provides an original 20-question practice assessment weighted by domain, and shows you how to turn results into a focused remediation plan. It also points you to the official Microsoft practice assessment, which you should take in addition to the questions here.

## Learning Objectives

By the end of this chapter, you will be able to:

1. Describe the exam format, scoring, and time-management strategies.
2. Complete a domain-weighted practice assessment under timed conditions.
3. Analyse results by domain and build a targeted remediation plan.
4. Use official practice resources and the exam sandbox effectively.

## Exam Objectives in Focus

This chapter supports the following areas of the published skills outline (paraphrased; always confirm against the current official study guide):

- All AI-103 skill areas, weighted approximately by the published percentages

## What You Will Build

You will sit the practice assessment in one 30-minute session, score it, map every miss to a chapter and lab, and produce a two-week remediation schedule.

![Figure 21.1: Published AI-103 skill-area weights (skills measured as of April 16, 2026)](images/fig-21-1-domain-weights.svg)

*Figure 21.1: Published AI-103 skill-area weights (skills measured as of April 16, 2026)*

## 21.1 Exam Format and Logistics

This section summarises what to expect: question types (multiple choice, multiple response, case studies, drag-and-drop style items), the passing score of 700, accommodations, online versus test-centre delivery, and the exam sandbox.

Because exam details can change, always verify the current information on the official exam page before you book.

## 21.2 Time Management and Question Strategy

Here you learn pacing targets, how to flag and return to questions, how to approach case studies, and how to read multiple-response questions carefully.

You will also learn to manage anxiety and avoid changing correct answers without a clear reason.

![Figure 21.2: The practice–analyse–remediate cycle](images/fig-21-2-remediation-cycle.svg)

*Figure 21.2: The practice–analyse–remediate cycle*

## 21.3 Using Official Practice Resources

This section explains how to use the official practice assessment on Microsoft Learn and AI Skills Navigator, Learn modules, and the exam sandbox alongside this book.

You will learn to treat practice scores as diagnostic signals rather than predictions.

## 21.4 Taking the Practice Assessment

Set a timer for 30 minutes, close notes and documentation, and answer all 20 questions below before checking the key.

Record your confidence (high, medium, low) for each answer; low-confidence correct answers also need review.

## 21.5 Remediation Planning

After scoring, map each missed or low-confidence question to its domain, chapter, and lab using Appendix A. Prioritise domains with high exam weight and low scores.

Build a two-week plan that alternates reading, labs, and review questions, and retake practice assessments at the end.

## 21.6 Practice Assessment (20 Questions)

Allow 30 minutes. Answer every question before checking the key. The distribution approximates the published domain weights.

**P1.** *(Plan and manage an Azure AI solution)* A healthcare client requires that no API keys exist in any environment and that all traffic stays on private networks. Which combination meets both requirements?

- A. API keys in Key Vault and public endpoints
- B. Managed identities with Entra ID authentication, local auth disabled, and private endpoints
- C. Shared access signatures and IP allow-lists
- D. Personal access tokens and VPN

**P2.** *(Plan and manage an Azure AI solution)* Traffic to a chat deployment is steady at a high baseline 24/7 and needs predictable latency. Which deployment option is most appropriate?

- A. Provisioned throughput
- B. Global batch
- C. Standard with minimal TPM
- D. Developer tier

**P3.** *(Plan and manage an Azure AI solution)* A developer needs to call models in a project but must not change networking or delete resources. Which type of role should be assigned?

- A. A control-plane Owner role
- B. Subscription Contributor
- C. No role
- D. A data-plane user role scoped to the project

**P4.** *(Plan and manage an Azure AI solution)* Which signal indicates that a search index may be serving stale content?

- A. Rising model temperature
- B. Low prompt tokens
- C. Failed or missed indexer runs and an unchanged document count
- D. High fluency scores

**P5.** *(Plan and manage an Azure AI solution)* You must automatically block deployment of a prompt change that lowers groundedness. Where should this control live?

- A. In the system message
- B. As an evaluation gate in the CI/CD pipeline
- C. In the content filter
- D. In the index schema

**P6.** *(Plan and manage an Azure AI solution)* An agent that can issue credits must be governed so that credits above a threshold need human sign-off. Which mechanism applies?

- A. Approval workflow with an oversight mode for high-risk tools
- B. Higher quota
- C. Semantic ranking
- D. Batch processing

**P7.** *(Implement generative AI and agentic solutions)* A RAG application returns fluent answers that cite documents not present in the retrieved results. Which two controls address this? (Choose the best option.)

- A. Raise temperature and top_p
- B. Larger embedding dimensions and more replicas
- C. Disable semantic ranking
- D. Groundedness evaluation and citation validation against retrieved IDs

**P8.** *(Implement generative AI and agentic solutions)* Users ask conversational follow-ups that retrieval cannot interpret alone. What should you add?

- A. More partitions
- B. A blocklist
- C. Query rewriting using conversation history
- D. Image captioning

**P9.** *(Implement generative AI and agentic solutions)* An agent must call an internal REST API described by an OpenAPI specification. What is the most direct integration?

- A. Paste the API documentation into the system message
- B. Register the API as an OpenAPI tool for the agent
- C. Fine-tune the model on the API
- D. Use speech-to-text

**P10.** *(Implement generative AI and agentic solutions)* A triage agent should pass complex customs questions to a specialist that then owns the conversation. Which pattern is this?

- A. Handoff
- B. Concurrent
- C. Reflection
- D. Batch

**P11.** *(Implement generative AI and agentic solutions)* The ticketing system rejects responses because fields are missing or mistyped. What should you implement?

- A. Higher temperature
- B. Longer prompts
- C. Speech synthesis
- D. Structured outputs with a strict JSON schema plus validation

**P12.** *(Implement generative AI and agentic solutions)* Costs rose sharply after a release. Which observability data pinpoints the cause most directly?

- A. Search index schema
- B. Number of resource groups
- C. Token usage by prompt version and component from traces
- D. Content filter categories

**P13.** *(Implement generative AI and agentic solutions)* Which evaluator checks whether an agent invoked the right tools with correct parameters?

- A. Fluency
- B. Tool-call accuracy
- C. Similarity
- D. Coherence

**P14.** *(Implement computer vision solutions)* A form must accept uploaded images, but some contain text instructing the assistant to approve claims. What should you do?

- A. Screen embedded text for prompt injection and treat it as untrusted data
- B. Treat OCR text as instructions
- C. Increase image detail
- D. Disable uploads permanently

**P15.** *(Implement computer vision solutions)* Marketing wants to change only the sky in a generated banner. Which technique applies?

- A. Text translation
- B. Batch transcription
- C. Hybrid search
- D. Mask-based inpainting

**P16.** *(Implement computer vision solutions)* You need consistent extraction of the same visual attributes from thousands of product photos. What should you configure?

- A. Free-form prompts at high temperature
- B. A rules engine only
- C. A Content Understanding analyzer with defined fields
- D. Speech translation

**P17.** *(Implement text analysis solutions)* Personal data must be removed from support emails before analytics. Which capability fits?

- A. Image generation
- B. PII detection and redaction
- C. Model router
- D. Index projections

**P18.** *(Implement text analysis solutions)* Domain terms such as depot names are misrecognised in transcripts. What is the best first step?

- A. Add a phrase list, then evaluate a custom speech model
- B. Increase TTS speed
- C. Use document translation
- D. Change regions

**P19.** *(Implement information extraction solutions)* Scanned PDFs are uploaded to the knowledge base but never appear in search results. What is missing?

- A. A blocklist
- B. Provisioned throughput
- C. A larger chat model
- D. OCR in the ingestion pipeline

**P20.** *(Implement information extraction solutions)* Agents need clean document representations with headings and tables preserved for reasoning. What output should the analyzer produce?

- A. Raw images only
- B. Audio files
- C. Markdown with grounding metadata
- D. Plain text without structure

### Practice Assessment Answer Key

| # | Answer | Explanation |
|---|---|---|
| P1 | B | Managed identities remove keys entirely and disabling local auth enforces it; private endpoints keep traffic private. |
| P2 | A | Provisioned throughput offers reserved capacity and predictable latency for steady high-volume workloads. |
| P3 | D | Data-plane roles allow inference without granting resource-management permissions. |
| P4 | C | Indexer execution history and document counts reveal ingestion problems that lead to stale answers. |
| P5 | B | CI/CD evaluation gates prevent regressions from reaching production. |
| P6 | A | Approval flows enforce human oversight for consequential actions. |
| P7 | D | Groundedness evaluation detects unsupported content and citation validation rejects fabricated references. |
| P8 | C | Rewriting follow-ups into standalone queries restores retrieval context. |
| P9 | B | OpenAPI tools let agents call described endpoints with structured arguments. |
| P10 | A | Handoff transfers control to another agent. |
| P11 | D | Schema-enforced outputs and validation guarantee machine-readable responses. |
| P12 | C | Token analytics from traces localise which change increased consumption. |
| P13 | B | Tool-call accuracy targets tool selection and parameter correctness. |
| P14 | A | Embedded text is an indirect injection vector and must be treated as untrusted. |
| P15 | D | Masks restrict edits to the selected region. |
| P16 | C | Analyzers provide structured, repeatable visual extraction. |
| P17 | B | PII detection identifies and redacts personal information. |
| P18 | A | Phrase lists quickly improve recognition of known terms; custom speech addresses persistent errors. |
| P19 | D | Image-only PDFs require OCR before their text can be indexed. |
| P20 | C | Markdown preserves structure and grounding supports citations. |

### Score Interpretation

| Score | Interpretation | Next step |
|---|---|---|
| 18–20 | Ready | Schedule the exam and complete the Chapter 22 review. |
| 14–17 | Nearly ready | Remediate missed domains using the map in Section 21.5. |
| Below 14 | Not yet ready | Repeat the labs for weak domains and retake in one week. |

## Exam Tips

> **Tip:** Treat low-confidence correct answers as misses during remediation—they indicate fragile knowledge.

## Key Takeaways

- Know the exam format, passing score, and logistics before exam day.
- Pace yourself and use flagging strategically.
- Combine this book's assessment with the official practice assessment.
- Remediate by domain weight and confidence, not just raw score.

## Further Reading

- [AI-103 study guide](https://learn.microsoft.com/credentials/certifications/resources/study-guides/ai-103)
- [Exam sandbox](https://aka.ms/examdemo)
- [Exam scoring and score reports](https://learn.microsoft.com/credentials/certifications/exam-scoring-reports)

---

*Draft status: the structure, objectives, and section summaries of this chapter are complete. Full prose, Python listings, and screenshots are written progressively and verified against the service versions in Appendix G. Last updated December 2026.*

**Next:** Chapter 22 provides a condensed final review for the days before the exam.
