---
chapter: 8
title: "Evaluate and Improve Application Quality"
part: "Part II — Build Grounded Generative Applications"
exam_domains: ['Implement generative AI and agentic solutions (30–35%)', 'Plan and manage an Azure AI solution (25–30%)']
last_updated: "December 2026"
skills_baseline: "April 16, 2026"
---

# Chapter 8: Evaluate and Improve Application Quality

> **Exam domain(s):** Implement generative AI and agentic solutions (30–35%); Plan and manage an Azure AI solution (25–30%)  
> **Skills baseline:** Microsoft AI-103 skills measured as of April 16, 2026  
> **Last updated:** December 2026

You cannot improve what you do not measure. This chapter introduces evaluation for generative AI: building test datasets, choosing metrics, running AI-assisted and code-based evaluators in Microsoft Foundry, detecting fabrications, and assessing safety. You will integrate evaluation into development and CI/CD so that every prompt, model, or retrieval change is backed by evidence.

## Learning Objectives

By the end of this chapter, you will be able to:

1. Build representative evaluation datasets, including edge cases and adversarial examples.
2. Select quality metrics such as groundedness, relevance, coherence, fluency, and similarity.
3. Run built-in and custom evaluators using the Foundry evaluation SDK and portal.
4. Detect fabrications and assess safety with risk and safety evaluators.
5. Use evaluation results to drive targeted improvements and CI/CD gates.

## Exam Objectives in Focus

This chapter supports the following areas of the published skills outline (paraphrased; always confirm against the current official study guide):

- Evaluating models and apps, including detecting fabrications, relevance, quality, and safety
- Applying responsible AI instrumentation such as evaluators and safety evaluations
- Monitoring grounding quality

## What You Will Build

Tidewater's product owner wants proof that the Policy Copilot is ready for customers. You will assemble a 100-question evaluation set, run groundedness, relevance, and safety evaluators, analyse failures by category, implement two improvements, and show the before-and-after comparison in the Foundry portal.

![Figure 8.1: The evaluation-driven improvement loop](images/fig-08-1-evaluation-loop.svg)

*Figure 8.1: The evaluation-driven improvement loop*

## 8.1 Design an Evaluation Strategy

This section distinguishes offline evaluation during development from online evaluation in production, and manual review from automated evaluators. You will define what 'good' means for each task identified in Chapter 1.

We explain how to combine a small golden dataset curated by experts with synthetic and production-sampled data.

## 8.2 Build Evaluation Datasets

Here you create datasets with questions, expected answers, ground-truth context, and tags for category and difficulty. You will use simulators to generate adversarial and multi-turn conversations.

The section discusses dataset versioning, avoiding leakage between prompt examples and test cases, and keeping datasets current as the knowledge base changes.

![Figure 8.2: Families of evaluators available for generative AI applications](images/fig-08-2-evaluator-families.svg)

*Figure 8.2: Families of evaluators available for generative AI applications*

## 8.3 Quality Evaluators and Fabrication Detection

This section covers AI-assisted evaluators (groundedness, relevance, coherence, fluency, retrieval quality) and mathematical metrics (F1, BLEU, ROUGE), explaining what each measures and its limits.

You will focus on groundedness as the main signal for fabrications and learn to inspect low-scoring rows rather than relying only on averages.

## 8.4 Safety and Risk Evaluation

Safety evaluators assess outputs for harmful content categories, protected-material leakage, and vulnerability to jailbreaks and indirect attacks. This section runs safety evaluations and introduces automated red teaming.

You will learn how safety evaluation complements runtime content filters and why both are needed.

## 8.5 Close the Loop: From Results to Improvements

Evaluation is only useful if it drives change. This section uses error analysis to cluster failures, prioritise fixes, and re-run evaluations to confirm improvement.

You will add an evaluation step to the CI/CD pipeline from Chapter 2 that blocks deployment when groundedness or safety scores fall below agreed thresholds.

## Exam Tips

> **Tip:** Groundedness measures whether an answer is supported by the provided context; relevance measures whether it addresses the question. Know the difference.

> **Tip:** Safety evaluations during development do not replace runtime content filters—scenario answers often require both.

## Key Takeaways

- Define task-specific quality criteria before choosing metrics.
- Curated golden datasets plus synthetic adversarial data give balanced coverage.
- Groundedness is the primary metric for detecting fabrications in RAG.
- Safety evaluations and red teaming complement runtime guardrails.
- Gate deployments on evaluation thresholds and investigate failures row by row.

## Further Reading

- [Evaluation of generative AI applications](https://learn.microsoft.com/azure/ai-foundry/concepts/evaluation-approach-gen-ai)
- [Evaluate with the Azure AI Evaluation SDK](https://learn.microsoft.com/azure/ai-foundry/how-to/develop/evaluate-sdk)
- [AI red teaming agent](https://learn.microsoft.com/azure/ai-foundry/concepts/ai-red-teaming-agent)

---

*Draft status: the structure, objectives, and section summaries of this chapter are complete. Full prose, Python listings, and screenshots are written progressively and verified against the service versions in Appendix G. Last updated December 2026.*

**Next:** Part III moves from single-call applications to agents, starting with roles, tools, and boundaries in Chapter 9.
