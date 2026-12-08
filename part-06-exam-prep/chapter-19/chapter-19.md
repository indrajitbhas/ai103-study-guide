---
chapter: 19
title: "Complete the Capstone"
part: "Part VI — Prepare for the Exam"
exam_domains: ['Plan and manage an Azure AI solution (25–30%)', 'Implement generative AI and agentic solutions (30–35%)', 'Implement computer vision solutions (10–15%)', 'Implement text analysis solutions (10–15%)', 'Implement information extraction solutions (10–15%)']
last_updated: "December 2026"
skills_baseline: "April 16, 2026"
---

# Chapter 19: Complete the Capstone

> **Exam domain(s):** Plan and manage an Azure AI solution (25–30%); Implement generative AI and agentic solutions (30–35%); Implement computer vision solutions (10–15%); Implement text analysis solutions (10–15%); Implement information extraction solutions (10–15%)  
> **Skills baseline:** Microsoft AI-103 skills measured as of April 16, 2026  
> **Last updated:** December 2026

The capstone brings every part of the book together into a single, working solution. You will extend the Tidewater assistant into an end-to-end claims and support platform that ingests documents, answers grounded questions, assesses damage photos, handles voice calls, orchestrates specialised agents with approvals, and is secured, monitored, evaluated, and governed. The capstone is designed to mirror the integrated scenarios that appear on the exam and to give you a portfolio project you can show to employers.

## Learning Objectives

By the end of this chapter, you will be able to:

1. Integrate retrieval, agents, vision, text, speech, and document extraction into one solution.
2. Apply security, cost, and responsible-AI controls consistently across components.
3. Deploy the solution through CI/CD with evaluation gates.
4. Demonstrate observability and present an evidence-backed solution review.

## Exam Objectives in Focus

This chapter supports the following areas of the published skills outline (paraphrased; always confirm against the current official study guide):

- All five skill areas of the AI-103 skills outline, applied together in an integrated scenario

## What You Will Build

A customer calls to report a damaged shipment, uploads a photo and a scanned bill of lading, and asks about compensation. Your system transcribes the call, extracts document fields, assesses the photo, retrieves the relevant policy, calculates compensation with a rules engine, proposes a claim for supervisor approval, and replies in the customer's language— while every step is traced, evaluated, and auditable.

![Figure 19.1: The integrated Tidewater claims and support platform](images/fig-19-1-capstone-architecture.svg)

*Figure 19.1: The integrated Tidewater claims and support platform*

## 19.1 Capstone Requirements and Acceptance Criteria

This section lists functional and non-functional requirements, including quality thresholds, latency targets, cost limits, and security controls, with acceptance tests for each.

You will plan the work in milestones that reuse artifacts from earlier chapters.

## 19.2 Reference Architecture

Here you review the final architecture: Foundry resource and projects, model deployments, Azure AI Search, Content Understanding, Speech, Language, Content Safety, agents, workflow orchestration, storage, and monitoring, all behind private networking with managed identities.

You will update the ADRs from Chapter 1 with decisions made during the book.

![Figure 19.2: Capstone delivery milestones](images/fig-19-2-capstone-milestones.svg)

*Figure 19.2: Capstone delivery milestones*

## 19.3 Build and Integrate

This section guides integration milestone by milestone: ingestion, Policy Copilot, Shipment and Claims agents, vision and document tools, voice front end, and orchestration.

Each milestone ends with an integration test and a short evaluation.

## 19.4 Deploy, Evaluate, and Operate

You will deploy through the CI/CD pipeline, run full quality and safety evaluations, load-test, and confirm dashboards and alerts.

The section includes a go-live checklist covering security, cost, observability, and responsible AI.

## 19.5 Present the Solution

The final section prepares a 10-minute solution review: business problem, architecture, evidence of quality and safety, cost, and open risks.

This mirrors how real projects are approved and reinforces the reasoning skills needed for scenario questions.

## Exam Tips

> **Tip:** Integrated scenarios often hide one decisive constraint (residency, latency, approval, cost). Identify it before evaluating answer options.

## Key Takeaways

- Real solutions combine multiple AI capabilities with consistent security and governance.
- Acceptance criteria and evaluation evidence turn a demo into a deliverable.
- CI/CD, observability, and audit trails are part of the solution, not extras.
- Explaining decisions clearly is as important as building them.

## Further Reading

- [Baseline Microsoft Foundry chat reference architecture](https://learn.microsoft.com/azure/architecture/ai-ml/architecture/baseline-microsoft-foundry-chat)
- [Azure Well-Architected Framework: AI workloads](https://learn.microsoft.com/azure/well-architected/ai/)
- [AI-103 study guide](https://learn.microsoft.com/credentials/certifications/resources/study-guides/ai-103)

---

*Draft status: the structure, objectives, and section summaries of this chapter are complete. Full prose, Python listings, and screenshots are written progressively and verified against the service versions in Appendix G. Last updated December 2026.*

**Next:** Chapter 20 practises the architecture reasoning that scenario questions demand.
