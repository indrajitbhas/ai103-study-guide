---
chapter: 20
title: "Make Architecture Decisions Under Constraints"
part: "Part VI — Prepare for the Exam"
exam_domains: ['Plan and manage an Azure AI solution (25–30%)', 'Implement generative AI and agentic solutions (30–35%)', 'Implement computer vision solutions (10–15%)', 'Implement text analysis solutions (10–15%)', 'Implement information extraction solutions (10–15%)']
last_updated: "December 2026"
skills_baseline: "April 16, 2026"
---

# Chapter 20: Make Architecture Decisions Under Constraints

> **Exam domain(s):** Plan and manage an Azure AI solution (25–30%); Implement generative AI and agentic solutions (30–35%); Implement computer vision solutions (10–15%); Implement text analysis solutions (10–15%); Implement information extraction solutions (10–15%)  
> **Skills baseline:** Microsoft AI-103 skills measured as of April 16, 2026  
> **Last updated:** December 2026

Exam scenarios rarely ask what a service does; they ask which design best satisfies a set of constraints. This chapter trains that reasoning. You will learn a structured method for reading scenarios, identifying decisive constraints, and eliminating distractors, then apply it to case studies that span all exam domains.

## Learning Objectives

By the end of this chapter, you will be able to:

1. Apply a repeatable method to analyse scenario-based questions.
2. Identify decisive constraints such as residency, latency, cost, security, and oversight.
3. Recognise common distractor patterns and eliminate them confidently.
4. Justify architecture choices with explicit trade-offs.

## Exam Objectives in Focus

This chapter supports the following areas of the published skills outline (paraphrased; always confirm against the current official study guide):

- Cross-domain reasoning across all AI-103 skill areas

## What You Will Build

You will work through six mini case studies—from a multilingual call centre to a regulated document-processing pipeline—each with conflicting requirements. For each, you will produce a decision, the constraint that drove it, and the alternatives you rejected.

![Figure 20.1: The READ method for scenario questions](images/fig-20-1-read-method.svg)

*Figure 20.1: The READ method for scenario questions*

## 20.1 A Method for Scenario Questions

This section introduces the READ method: Requirements (what must be true), Exclusions (what is ruled out), Approach (which service or pattern), and Defend (why alternatives fail).

You will practise it on short examples before tackling full case studies.

## 20.2 Decisive Constraints

Here you catalogue constraints that commonly decide answers: data residency, network isolation, keyless access, latency, throughput, cost, exactness, human oversight, accessibility, and language coverage.

You will learn the service features and patterns each constraint typically points to.

![Figure 20.2: Constraints that most often decide scenario answers](images/fig-20-2-decisive-constraints.svg)

*Figure 20.2: Constraints that most often decide scenario answers*

## 20.3 Distractor Patterns

This section analyses common distractors: over-engineered solutions, services that sound right but solve a different problem, answers that meet functional requirements but break a constraint, and outdated practices such as API keys in code.

You will practise eliminating options quickly to save time.

## 20.4 Case Studies

The core of the chapter presents six case studies, each followed by a worked decision and discussion.

Topics include model selection under cost limits, RAG under strict security trimming, agent oversight, vision safety, speech accuracy, and document extraction at scale.

## Exam Tips

> **Tip:** Underline every 'must', 'minimise', and 'without' in a scenario—they usually define the decisive constraint.

> **Tip:** When two options both work, the exam usually prefers the one with less operational overhead and stronger security.

## Key Takeaways

- Use a structured method to read and decide on scenarios.
- Identify the single decisive constraint before comparing options.
- Eliminate distractors that over-engineer or violate constraints.
- Prefer managed, secure, least-effort solutions that meet all requirements.

## Further Reading

- [Azure Architecture Center](https://learn.microsoft.com/azure/architecture/)
- [Azure Well-Architected Framework](https://learn.microsoft.com/azure/well-architected/)
- [AI-103 study guide](https://learn.microsoft.com/credentials/certifications/resources/study-guides/ai-103)

---

*Draft status: the structure, objectives, and section summaries of this chapter are complete. Full prose, Python listings, and screenshots are written progressively and verified against the service versions in Appendix G. Last updated December 2026.*

**Next:** Chapter 21 measures readiness with a practice assessment and a remediation plan.
