---
chapter: 1
title: "From Business Requirement to AI Architecture"
part: "Part I — Design a Dependable AI Application"
exam_domains: ['Plan and manage an Azure AI solution (25–30%)']
last_updated: "December 2026"
skills_baseline: "April 16, 2026"
---

# Chapter 1: From Business Requirement to AI Architecture

> **Exam domain(s):** Plan and manage an Azure AI solution (25–30%)  
> **Skills baseline:** Microsoft AI-103 skills measured as of April 16, 2026  
> **Last updated:** December 2026

Every successful AI application starts long before the first model call. It starts with a business problem that someone can describe in plain language, a set of users who will judge the result, and constraints that the solution must respect. This chapter teaches you to translate a loosely worded requirement into an architecture you can defend in a design review and on the exam. You will learn to separate what the business wants from what a model can reliably deliver, to choose between large language models, small language models, multimodal models, and purpose-built Foundry Tools, and to record your decisions so that the rest of the book can build on them. Throughout the book we follow Tidewater Logistics, a fictional mid-sized freight company that wants an AI assistant for its customer-support, claims, and warehouse teams.

## Learning Objectives

By the end of this chapter, you will be able to:

1. Decompose a business requirement into AI tasks, inputs, outputs, and measurable success criteria.
2. Select an appropriate model type (LLM, SLM, multimodal, or Foundry Tool) for each task and justify the trade-offs.
3. Map tasks to Microsoft Foundry services for generation, grounding, vector search, agents, and multimodal processing.
4. Produce a lightweight architecture decision record (ADR) that captures assumptions, risks, and open questions.

## Exam Objectives in Focus

This chapter supports the following areas of the published skills outline (paraphrased; always confirm against the current official study guide):

- Choosing a suitable model for each task, including LLMs, small language models, multimodal models, and Foundry Tools
- Choosing Foundry services for generative tasks, grounding, vector search, agent workflows, and multimodal processing
- Choosing a retrieval and indexing approach

## What You Will Build

Tidewater Logistics receives thousands of customer emails, scanned delivery receipts, damage photos, and phone calls every week. Leadership asks for "an AI assistant that answers customers and speeds up claims." In this chapter you turn that sentence into a task inventory, a model-selection matrix, and a one-page reference architecture that names every Azure component, data flow, and trust boundary. The artifacts you create here become the design baseline for all later labs.

![Figure 1.1: The requirement-to-architecture workflow used throughout the book](images/fig-01-1-requirement-to-architecture.svg)

*Figure 1.1: The requirement-to-architecture workflow used throughout the book*

## 1.1 Frame the Problem Before the Technology

This section introduces a repeatable requirement-framing technique: identify the actor, the decision or action the AI will support, the information it needs, and the consequence of a wrong answer. You will practice rewriting vague goals such as "use AI for claims" into precise statements like "extract claim number, date, and damage description from uploaded receipts with at least 95% field accuracy and route low-confidence documents to a human."

We also cover how to recognise problems that do not need generative AI at all. Deterministic rules, classic search, or a form-recognition model are often cheaper, faster, and easier to govern. Knowing when not to use an LLM is a skill the exam rewards through scenario questions that include tempting but unnecessary options.

## 1.2 Decompose Requirements into AI Tasks

Here you break a solution into discrete tasks—classify, extract, summarise, retrieve, generate, converse, act—and attach to each one an input modality, an output contract, a latency budget, and a quality metric. The result is a task inventory that makes the later model and service choices almost mechanical.

The section explains why task decomposition matters for evaluation, cost, and safety. A single giant prompt that tries to do everything is hard to test and expensive to run; smaller, well-bounded tasks can be evaluated independently, assigned to smaller models, and monitored separately in production.

![Figure 1.2: Model and tool families available in Microsoft Foundry](images/fig-01-2-model-selection.svg)

*Figure 1.2: Model and tool families available in Microsoft Foundry*

## 1.3 Choose the Right Model Type for Each Task

This section compares frontier LLMs, reasoning models, small language models, multimodal models, embedding models, and prebuilt Foundry Tools such as Language, Translator, Speech, Vision, Document Intelligence, and Content Understanding. You will build a selection matrix that weighs capability, context window, latency, cost per thousand tokens, regional availability, and data-handling requirements.

We discuss the model catalog in Microsoft Foundry, model cards, benchmark leaderboards, and the importance of testing candidate models on your own evaluation set rather than relying only on public benchmarks. You will also learn when a fine-tuned small model can outperform a general-purpose large model for a narrow task.

## 1.4 Map Tasks to Foundry Services

With tasks and models identified, this section maps each task to a concrete service: Foundry Models deployments for generation, Azure AI Search for retrieval and vector search, Foundry Agent Service for tool-using agents, Content Understanding for multimodal extraction, and Azure AI Content Safety for moderation. Each mapping is accompanied by the reason it was chosen and the alternative that was rejected.

You will also see how knowledge, memory, and tool integrations fit together in an agent architecture: what belongs in a search index, what belongs in conversation state, and what should be exposed as a callable tool with its own permissions.

## 1.5 Record Decisions with an Architecture Decision Record

The final section introduces a concise ADR template stored in `assets/templates/`. You will document the context, the decision, the options considered, the consequences, and the date of the decision—essential in a field where services and model versions change every few months.

We close with a reference architecture diagram for Tidewater Logistics that identifies trust boundaries, data stores, identities, and network paths. Later chapters revisit this diagram as security, cost, and responsible-AI requirements are layered on top.

## Exam Tips

> **Tip:** When a scenario stresses low latency, high volume, and a narrow task, look first at small models or prebuilt Foundry Tools before a frontier LLM.

> **Tip:** If an answer option adds generative AI to a problem that a deterministic rule solves exactly, it is usually a distractor.

## Key Takeaways

- Start with the business outcome, the user, and the cost of a wrong answer—not with a model name.
- Decompose solutions into small, testable AI tasks, each with an input, output contract, and metric.
- Choose the smallest model or most specialised Foundry Tool that meets the quality bar.
- Map every task to a specific Foundry service and record the rejected alternatives.
- Capture decisions in dated ADRs because services, models, and quotas change frequently.

## Further Reading

- [Microsoft Foundry documentation](https://learn.microsoft.com/azure/ai-foundry/)
- [Azure Well-Architected Framework: AI workloads](https://learn.microsoft.com/azure/well-architected/ai/)
- [Azure Architecture Center: AI and machine learning](https://learn.microsoft.com/azure/architecture/ai-ml/)

---

*Draft status: the structure, objectives, and section summaries of this chapter are complete. Full prose, Python listings, and screenshots are written progressively and verified against the service versions in Appendix G. Last updated December 2026.*

**Next:** Chapter 2 turns the architecture into real Azure resources by creating the Foundry resource, project, and connections.
