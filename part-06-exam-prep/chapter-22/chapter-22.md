---
chapter: 22
title: "Final Review"
part: "Part VI — Prepare for the Exam"
exam_domains: ['Plan and manage an Azure AI solution (25–30%)', 'Implement generative AI and agentic solutions (30–35%)', 'Implement computer vision solutions (10–15%)', 'Implement text analysis solutions (10–15%)', 'Implement information extraction solutions (10–15%)']
last_updated: "December 2026"
skills_baseline: "April 16, 2026"
---

# Chapter 22: Final Review

> **Exam domain(s):** Plan and manage an Azure AI solution (25–30%); Implement generative AI and agentic solutions (30–35%); Implement computer vision solutions (10–15%); Implement text analysis solutions (10–15%); Implement information extraction solutions (10–15%)  
> **Skills baseline:** Microsoft AI-103 skills measured as of April 16, 2026  
> **Last updated:** December 2026

This final chapter is a condensed review designed for the last few days before the exam. It summarises the most important concepts, decision rules, and service distinctions from every domain, followed by an exam-day checklist. Use it to refresh, not to learn for the first time—if a topic here feels unfamiliar, return to the referenced chapter.

## Learning Objectives

By the end of this chapter, you will be able to:

1. Recall key concepts and decision rules for every exam domain.
2. Distinguish commonly confused services and features.
3. Prepare logistics and mindset for exam day.

## Exam Objectives in Focus

This chapter supports the following areas of the published skills outline (paraphrased; always confirm against the current official study guide):

- All AI-103 skill areas (summary review)

## What You Will Build

There is no build in this chapter. Instead, you will complete a one-page self-check for each domain and the exam-day checklist.

![Figure 22.1: The five AI-103 skill areas and their core themes](images/fig-22-1-domain-summary.svg)

*Figure 22.1: The five AI-103 skill areas and their core themes*

## 22.1 Plan and Manage an Azure AI Solution — Review

Foundry resources hold networking and quotas; projects hold agents, evaluations, and files. Choose deployment types by residency and workload shape: standard for bursty traffic, provisioned for steady high volume, batch for offline jobs. Use managed identities, disable keys, apply least-privilege data-plane roles, and isolate networks with private endpoints.

Monitor quotas, costs, drift, safety events, grounding quality, and index health. Configure content filters, prompt shields, evaluators, audit trails, and approval workflows, and govern agents with oversight modes and tool-access controls (Chapters 1–4, 18).

## 22.2 Implement Generative AI and Agentic Solutions — Review

Engineer prompts with clear roles and output contracts; use structured outputs for machine-consumed responses; tune parameters per task; apply reflection when quality gains justify cost. Build RAG with hybrid retrieval and semantic ranking, cite sources, and troubleshoot stage by stage. Evaluate groundedness, relevance, and safety, and gate deployments on results.

Define agents with precise instructions, minimal tool schemas, and boundaries; add approvals and idempotency; orchestrate multiple agents only when responsibilities differ; route across models; use rules engines for exact logic; and trace everything (Chapters 5–12).

## 22.3 Implement Computer Vision Solutions — Review

Use multimodal models for flexible visual reasoning and Content Understanding for structured, repeatable extraction from images and video. Keep alt text concise with separate extended descriptions. Generate and edit images and videos with appropriate controls and masks.

Screen visual inputs and outputs, treat embedded text as untrusted, and enforce watermark and brand policies (Chapters 13–14).

## 22.4 Implement Text Analysis Solutions — Review

Choose prebuilt Language features for consistent, low-cost extraction, sentiment, and PII redaction; use LLMs for flexible or domain-specific tasks. Use Translator with glossaries for consistent terminology and LLM translation for tone.

For speech, choose real-time or batch transcription, use SSML for synthesis, improve domain accuracy with phrase lists and custom speech, and measure with WER (Chapters 15–16).

## 22.5 Implement Information Extraction Solutions — Review

Ingest with OCR and layout extraction, chunk by structure, enrich with skills, embed, and index for hybrid search. Monitor indexer health. Use prebuilt document models for standard types and Content Understanding analyzers for variable layouts and markdown output.

Validate extracted data with confidence thresholds and business rules, and route exceptions to human review (Chapters 6, 17).

## Commonly Confused Pairs

| Often confused | Key distinction |
|---|---|
| Groundedness vs. relevance | Supported by context vs. addresses the question |
| Content filters vs. prompt shields | Harmful content categories vs. jailbreak and indirect injection attacks |
| Control-plane vs. data-plane roles | Manage resources vs. use models and data |
| Agent vs. workflow | Dynamic tool selection vs. fixed, auditable sequence |
| Standard vs. provisioned vs. batch | Bursty pay-per-token vs. reserved steady capacity vs. discounted offline |
| Prebuilt Language vs. LLM extraction | Consistent and cheap vs. flexible and contextual |
| Translator vs. LLM translation | Glossary consistency at scale vs. tone and context adaptation |
| Multimodal chat vs. Content Understanding | Flexible reasoning vs. structured repeatable extraction |

## Exam-Day Checklist

- [ ] Confirm the exam appointment, time zone, and identification requirements.
- [ ] For online delivery, run the system test and prepare a clean, quiet room.
- [ ] Review the decision rules in this chapter—nothing new.
- [ ] Sleep well; arrive or log in early.
- [ ] Read every scenario for its decisive constraint; flag and return rather than stall.
- [ ] Review flagged questions only if time remains, and change answers only with a clear reason.

## Exam Tips

> **Tip:** Read the last sentence of a scenario question first to know what is being asked, then read the scenario for constraints.

## Key Takeaways

- Review decision rules, not raw facts, in the final days.
- Know the commonly confused pairs cold.
- Prepare logistics in advance to protect your focus on exam day.
- After passing, renew annually through the free online renewal assessment.

## Further Reading

- [AI-103 study guide](https://learn.microsoft.com/credentials/certifications/resources/study-guides/ai-103)
- [Certification renewal](https://learn.microsoft.com/credentials/certifications/renew-your-microsoft-certification)
- [Microsoft Learn](https://learn.microsoft.com/training/)

---

*Draft status: the structure, objectives, and section summaries of this chapter are complete. Full prose, Python listings, and screenshots are written progressively and verified against the service versions in Appendix G. Last updated December 2026.*

**Next:** Continue to the back matter for the exam coverage map, glossary, and resources. Good luck on your exam!
