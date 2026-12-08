---
chapter: 5
title: "Engineer Prompts and Structured Responses"
part: "Part II — Build Grounded Generative Applications"
exam_domains: ['Implement generative AI and agentic solutions (30–35%)']
last_updated: "December 2026"
skills_baseline: "April 16, 2026"
---

# Chapter 5: Engineer Prompts and Structured Responses

> **Exam domain(s):** Implement generative AI and agentic solutions (30–35%)  
> **Skills baseline:** Microsoft AI-103 skills measured as of April 16, 2026  
> **Last updated:** December 2026

Prompts are the primary interface between your application and a model, and structured outputs are the contract between the model and the rest of your code. This chapter treats prompt engineering as an engineering discipline: versioned, tested, and measured. You will design system messages, use few-shot examples, tune generation parameters, request JSON that conforms to a schema, and apply reflection and self-critique patterns that improve answer quality on difficult tasks.

## Learning Objectives

By the end of this chapter, you will be able to:

1. Design system messages that define role, scope, tone, and refusal behaviour.
2. Apply zero-shot, few-shot, and step-by-step prompting techniques and choose among them.
3. Tune generation parameters such as temperature, top_p, max tokens, and reasoning effort.
4. Produce schema-conformant JSON using structured outputs and validate it in Python.
5. Implement reflection and self-critique loops and evaluate whether they improve results.

## Exam Objectives in Focus

This chapter supports the following areas of the published skills outline (paraphrased; always confirm against the current official study guide):

- Tuning generation behaviour through prompt engineering and model parameters
- Implementing model reflection, chain-of-thought evaluations, and self-critique loops
- Extracting structured JSON outputs with generative prompting

## What You Will Build

Tidewater's support assistant must answer politely, stay on shipping topics, refuse requests outside policy, and return a JSON object that the ticketing system can ingest: intent, urgency, order number, and a draft reply. You will build a prompt template library, a Pydantic schema for the response, and a small test harness that scores prompt variants on a labelled set of customer emails.

![Figure 5.1: The layers of a production prompt](images/fig-05-1-prompt-anatomy.svg)

*Figure 5.1: The layers of a production prompt*

## 5.1 Anatomy of an Effective Prompt

This section breaks a prompt into system instructions, context, examples, the user request, and output format. You will learn why clear role statements, explicit boundaries, and delimiters around untrusted content reduce both errors and injection risk.

We also cover message roles in chat APIs and how instruction placement affects model behaviour, with before-and-after examples from the Tidewater assistant.

## 5.2 Prompting Techniques and When to Use Them

Zero-shot prompts are cheap; few-shot prompts teach format and tone; decomposition prompts break a hard task into steps. This section compares the techniques using the same support emails and measures their effect on accuracy and token cost.

You will learn how reasoning models change prompting practice—often needing less step-by-step instruction and more precise goals—and how to avoid leaking internal reasoning into user-facing answers.

![Figure 5.2: A reflection loop with an explicit stopping rule](images/fig-05-2-reflection-loop.svg)

*Figure 5.2: A reflection loop with an explicit stopping rule*

## 5.3 Tune Generation Parameters

Temperature, top_p, frequency and presence penalties, max output tokens, stop sequences, seed, and reasoning effort all shape the output. This section explains each parameter with experiments that show its practical effect.

You will develop default parameter profiles for deterministic extraction, creative drafting, and conversational support, and learn which parameters reasoning models support.

## 5.4 Structured Outputs and Schema Validation

Downstream systems need predictable data. This section uses JSON schema-based structured outputs and function definitions to guarantee shape, and Pydantic models to validate content. You will handle refusals, missing fields, and enum violations.

We discuss the difference between JSON mode and strict schema enforcement, and design schemas that are easy for models to satisfy—flat where possible, with descriptions on every field.

## 5.5 Reflection, Self-Critique, and Prompt Versioning

Reflection asks the model to review and improve its own draft against explicit criteria. This section implements a generate-critique-revise loop, measures its benefit, and shows when the extra latency and cost are not worth it.

Finally, you will store prompts as versioned templates in source control (for example, Prompty files), attach evaluation results to each version, and roll back when a change regresses quality.

## Exam Tips

> **Tip:** Low temperature suits extraction and classification; higher temperature suits brainstorming. Questions about inconsistent JSON usually point to structured outputs, not temperature alone.

> **Tip:** Self-critique loops improve quality but add latency and cost—expect scenario questions that ask you to weigh that trade-off.

## Key Takeaways

- A good prompt states role, scope, context, examples, and output format explicitly.
- Choose techniques by measuring them on a labelled set, not by intuition.
- Parameter profiles should match the task: deterministic for extraction, freer for drafting.
- Use schema-enforced structured outputs plus validation for any machine-consumed response.
- Version prompts like code and attach evaluation evidence to every change.

## Further Reading

- [Prompt engineering techniques](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/prompt-engineering)
- [Structured outputs](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/structured-outputs)
- [Reasoning models](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/reasoning)

---

*Draft status: the structure, objectives, and section summaries of this chapter are complete. Full prose, Python listings, and screenshots are written progressively and verified against the service versions in Appendix G. Last updated December 2026.*

**Next:** Chapter 6 prepares Tidewater's documents so the assistant can ground its answers in real company knowledge.
