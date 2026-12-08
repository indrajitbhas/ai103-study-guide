---
chapter: 11
title: "Orchestrate Multiple Agents and Models"
part: "Part III — Develop Controlled Agent Workflows"
exam_domains: ['Implement generative AI and agentic solutions (30–35%)']
last_updated: "December 2026"
skills_baseline: "April 16, 2026"
---

# Chapter 11: Orchestrate Multiple Agents and Models

> **Exam domain(s):** Implement generative AI and agentic solutions (30–35%)  
> **Skills baseline:** Microsoft AI-103 skills measured as of April 16, 2026  
> **Last updated:** December 2026

As requirements grow, a single agent with many tools becomes hard to steer and test. This chapter introduces orchestration: splitting work among specialised agents, routing requests to the right model, and combining LLMs with rules engines. You will compare orchestration patterns—sequential, concurrent, handoff, group chat, and planner-executor—and learn how to choose among them without creating an unmanageable system.

## Learning Objectives

By the end of this chapter, you will be able to:

1. Compare multi-agent orchestration patterns and choose one for a scenario.
2. Implement connected agents and handoffs using Foundry Agent Service and Microsoft Agent Framework.
3. Route requests across models by complexity, cost, and modality.
4. Combine LLM reasoning with deterministic rules engines in hybrid flows.

## Exam Objectives in Focus

This chapter supports the following areas of the published skills outline (paraphrased; always confirm against the current official study guide):

- Implementing orchestrated multi-agent solutions
- Orchestrating multiple models, flows, or hybrid LLM and rules engines
- Designing workflows, tool-augmented flows, and multistep reasoning pipelines

## What You Will Build

Tidewater's assistant now covers support, claims, and customs documentation. You will split it into a triage agent that routes requests, a claims agent with approval controls, a customs agent that reads trade documents, and a rules engine that calculates compensation exactly. A model router sends simple questions to a small model and complex ones to a reasoning model.

![Figure 11.1: A triage agent coordinating specialised agents and a rules engine](images/fig-11-1-multi-agent-topology.svg)

*Figure 11.1: A triage agent coordinating specialised agents and a rules engine*

## 11.1 When to Use Multiple Agents

This section explains the benefits—separation of concerns, focused instructions, independent testing—and the costs—latency, token overhead, and debugging complexity—of multi-agent systems.

You will apply a simple test: split only when responsibilities, tools, or permissions differ meaningfully.

## 11.2 Orchestration Patterns

Here you study sequential pipelines, concurrent fan-out/fan-in, handoff, group chat with a moderator, and planner-executor (magentic) patterns, each illustrated with a Tidewater example.

You will learn how each pattern handles shared state, failures, and termination conditions.

![Figure 11.2: Common multi-agent orchestration patterns](images/fig-11-2-orchestration-patterns.svg)

*Figure 11.2: Common multi-agent orchestration patterns*

## 11.3 Implement Connected Agents and Workflows

This section implements a triage agent that delegates to specialised agents as tools, then re-implements the flow as an explicit workflow using Microsoft Agent Framework.

You will compare developer experience, observability, and control between the two approaches.

## 11.4 Model Routing and Hybrid LLM–Rules Flows

Not every request needs your most capable model. This section builds a router that classifies requests and selects a model, and evaluates the cost and quality impact. The Foundry model router is presented as a managed alternative.

You will also move exact computations—compensation amounts, tariff lookups—into a rules engine called as a tool, keeping the LLM for language understanding.

## Exam Tips

> **Tip:** If calculations must be exact and auditable, expect the correct answer to delegate them to deterministic code or a rules engine.

> **Tip:** More agents is not automatically better; choose the simplest pattern that meets the requirement.

## Key Takeaways

- Split into multiple agents only when responsibilities, tools, or permissions differ.
- Choose orchestration patterns based on dependency structure, parallelism, and control needs.
- Connected agents are quick to build; explicit workflows give more control and observability.
- Route requests to the cheapest model that meets quality requirements.
- Use rules engines for exact logic and LLMs for language understanding.

## Further Reading

- [Connected agents in Foundry Agent Service](https://learn.microsoft.com/azure/ai-foundry/agents/how-to/connected-agents)
- [Microsoft Agent Framework overview](https://learn.microsoft.com/agent-framework/overview/agent-framework-overview)
- [Model router for Microsoft Foundry](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/model-router)

---

*Draft status: the structure, objectives, and section summaries of this chapter are complete. Full prose, Python listings, and screenshots are written progressively and verified against the service versions in Appendix G. Last updated December 2026.*

**Next:** Chapter 12 makes the deployed agents observable so you can diagnose and improve them in production.
