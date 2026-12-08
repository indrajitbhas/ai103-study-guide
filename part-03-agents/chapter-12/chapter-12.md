---
chapter: 12
title: "Observe and Diagnose Deployed Agents"
part: "Part III — Develop Controlled Agent Workflows"
exam_domains: ['Implement generative AI and agentic solutions (30–35%)', 'Plan and manage an Azure AI solution (25–30%)']
last_updated: "December 2026"
skills_baseline: "April 16, 2026"
---

# Chapter 12: Observe and Diagnose Deployed Agents

> **Exam domain(s):** Implement generative AI and agentic solutions (30–35%); Plan and manage an Azure AI solution (25–30%)  
> **Skills baseline:** Microsoft AI-103 skills measured as of April 16, 2026  
> **Last updated:** December 2026

Once agents reach production, you need to see what they are doing and why. This chapter sets up observability with OpenTelemetry tracing, Application Insights, and Foundry monitoring. You will analyse token usage and latency, track safety signals and quality drift, evaluate agent behaviour with agent-specific evaluators, and perform structured error analysis on real conversations.

## Learning Objectives

By the end of this chapter, you will be able to:

1. Instrument applications and agents with OpenTelemetry tracing.
2. Analyse token usage, latency breakdowns, and cost per conversation.
3. Monitor safety events, quality drift, and grounding quality in production.
4. Evaluate agent behaviour with intent resolution, tool-call accuracy, and task adherence evaluators.
5. Perform error analysis and feed findings back into development.

## Exam Objectives in Focus

This chapter supports the following areas of the published skills outline (paraphrased; always confirm against the current official study guide):

- Setting up observability with tracing, token analytics, safety signals, and latency breakdowns
- Integrating monitoring into deployed agents, evaluating agent behaviour, and performing error analysis
- Monitoring model performance, drift, safety events, and grounding quality

## What You Will Build

Two weeks after launch, Tidewater sees rising costs and a few complaints about wrong claim categories. You will use traces to find a tool-selection bug, a token-heavy prompt, and a drift in groundedness after a policy update, then build a monitoring dashboard with alerts so the team spots such issues within hours instead of weeks.

![Figure 12.1: Layers of observability for deployed agents](images/fig-12-1-observability-stack.svg)

*Figure 12.1: Layers of observability for deployed agents*

## 12.1 Tracing Fundamentals

This section explains spans, traces, attributes, and the OpenTelemetry semantic conventions for generative AI. You will enable tracing for the Foundry SDK and agent runs and view traces in the Foundry portal and Application Insights.

We discuss what to capture—and what not to capture—given privacy requirements, including options to omit message content.

## 12.2 Token Analytics and Latency Breakdown

Here you break down latency by stage—retrieval, model time-to-first-token, tool execution—and tokens by agent, tool, and prompt version.

You will build KQL queries and workbooks that show cost per conversation and identify expensive outliers.

![Figure 12.2: Spans recorded for a single agent run](images/fig-12-2-trace-anatomy.svg)

*Figure 12.2: Spans recorded for a single agent run*

## 12.3 Monitoring Quality, Safety, and Drift

This section configures continuous evaluation on sampled production traffic, tracks safety filter triggers, and detects drift in groundedness or relevance after content or model changes.

You will set alert rules and define who responds to each alert.

## 12.4 Evaluate Agent Behaviour

Agents need more than answer-quality metrics. This section uses agent evaluators for intent resolution, tool-call accuracy, and task adherence, applied to traced conversations.

You will compare agent versions using the same conversation set.

## 12.5 Error Analysis in Practice

The final section turns observations into improvements: sample failing conversations, categorise root causes, quantify impact, and prioritise fixes.

You will create a weekly review ritual and a template for recording findings.

## Exam Tips

> **Tip:** For 'which step is slow' questions, look for distributed tracing with per-span latency rather than aggregate metrics.

> **Tip:** Agent-specific evaluators (tool-call accuracy, intent resolution, task adherence) assess behaviour that answer-quality metrics miss.

## Key Takeaways

- OpenTelemetry tracing reveals each step of an agent run.
- Token and latency breakdowns locate cost and performance problems precisely.
- Continuous evaluation on sampled traffic detects quality and safety drift.
- Agent evaluators measure tool use and task completion, not just answer text.
- Regular error analysis converts observations into prioritised fixes.

## Further Reading

- [Trace your application with Microsoft Foundry](https://learn.microsoft.com/azure/ai-foundry/how-to/develop/trace-application)
- [Azure Monitor OpenTelemetry overview](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-overview)
- [Agent evaluators](https://learn.microsoft.com/azure/ai-foundry/concepts/evaluation-evaluators/agent-evaluators)

---

*Draft status: the structure, objectives, and section summaries of this chapter are complete. Full prose, Python listings, and screenshots are written progressively and verified against the service versions in Appendix G. Last updated December 2026.*

**Next:** Part IV turns to images, video, text, and speech, beginning with visual understanding in Chapter 13.
