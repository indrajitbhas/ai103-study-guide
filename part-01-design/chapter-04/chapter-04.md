---
chapter: 4
title: "Plan Capacity, Deployment, and Operating Costs"
part: "Part I — Design a Dependable AI Application"
exam_domains: ['Plan and manage an Azure AI solution (25–30%)']
last_updated: "December 2026"
skills_baseline: "April 16, 2026"
---

# Chapter 4: Plan Capacity, Deployment, and Operating Costs

> **Exam domain(s):** Plan and manage an Azure AI solution (25–30%)  
> **Skills baseline:** Microsoft AI-103 skills measured as of April 16, 2026  
> **Last updated:** December 2026

A prototype that works for ten users can fail—or bankrupt a budget—at ten thousand. This chapter teaches you to plan capacity and cost for model and agent workloads. You will learn how tokens-per-minute and requests-per-minute quotas work, how to handle throttling gracefully, when provisioned throughput makes sense, and how to estimate and monitor the total cost of a solution, including search, storage, and observability.

## Learning Objectives

By the end of this chapter, you will be able to:

1. Explain quotas, rate limits, and the relationship between tokens per minute and requests per minute.
2. Implement retry with exponential backoff and graceful degradation for throttled requests.
3. Compare pay-as-you-go, provisioned throughput, and batch deployments for a given workload profile.
4. Build a cost model that covers models, search, storage, and monitoring, and set budgets and alerts.

## Exam Objectives in Focus

This chapter supports the following areas of the published skills outline (paraphrased; always confirm against the current official study guide):

- Managing quotas, scaling, rate limits, and cost footprints for model and agent workloads
- Choosing deployment options

## What You Will Build

Tidewater expects 3,000 support conversations per day, with peaks during the holiday shipping season. You will estimate token consumption per conversation, size quotas for normal and peak load, decide whether provisioned throughput is justified, and build a cost dashboard with budget alerts. You will also load-test the assistant to see throttling in action.

![Figure 4.1: Request flow with retry, fallback, and caching](images/fig-04-1-throttling-strategy.svg)

*Figure 4.1: Request flow with retry, fallback, and caching*

## 4.1 Understand Quotas and Rate Limits

This section explains how quota is assigned per subscription, region, and model, and how it is allocated to deployments as tokens per minute (TPM). You will see how requests per minute (RPM) are derived and why a few long prompts can exhaust capacity faster than many short ones.

We cover how to read rate-limit headers, how to request quota increases, and how to distribute load across deployments and regions.

## 4.2 Handle Throttling Gracefully

Every production client must expect HTTP 429 responses. This section implements exponential backoff with jitter, honours retry-after headers, and adds circuit breakers and fallbacks such as a smaller model or a cached answer.

You will also learn queue-based load levelling for non-interactive work and how an API gateway can apply token-based rate limits and load balancing across multiple backends.

![Figure 4.2: Cost components of a production AI solution](images/fig-04-2-cost-components.svg)

*Figure 4.2: Cost components of a production AI solution*

## 4.3 Choose a Deployment Strategy for Cost and Throughput

This section compares standard (pay-per-token), provisioned throughput units, and batch deployments. You will learn to read a workload profile—steady versus bursty, interactive versus offline—and pick the most economical option.

We discuss spillover patterns that combine provisioned capacity for baseline traffic with standard deployments for peaks, and the role of prompt caching and shorter prompts in reducing spend.

## 4.4 Estimate and Control Operating Costs

Model tokens are only part of the bill. Here you build a cost model in a spreadsheet template that includes search units, storage, document processing, speech minutes, monitoring ingestion, and agent tool calls.

You will set Azure budgets, cost alerts, and tags so that every euro or dollar can be attributed to a project and environment. The section also lists the most common causes of unexpected AI costs.

## 4.5 Scale Agents and Supporting Services

Agents multiply model calls: a single user turn can trigger planning, tool calls, and reflection. This section shows how to estimate calls per turn, cap iterations, and scale supporting services such as Azure AI Search replicas and partitions.

We close with a capacity-planning checklist for go-live reviews.

## Exam Tips

> **Tip:** For steady, predictable, high-volume traffic with strict latency needs, provisioned throughput is often the intended answer; for offline bulk jobs, batch is usually cheaper.

> **Tip:** A 429 response means rate limiting—answers involving retry with backoff or more quota address it; changing temperature does not.

## Key Takeaways

- Quota is allocated as tokens per minute per deployment; long prompts consume it quickly.
- Clients must retry with exponential backoff and honour retry-after headers.
- Match the deployment type to the workload: standard for bursty, provisioned for steady, batch for offline.
- Cost models must include search, storage, processing, and monitoring—not just tokens.
- Agents multiply calls per turn, so cap iterations and measure tokens per task.

## Further Reading

- [Azure OpenAI quotas and limits](https://learn.microsoft.com/azure/ai-services/openai/quotas-limits)
- [Provisioned throughput concepts](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/provisioned-throughput)
- [Azure Cost Management documentation](https://learn.microsoft.com/azure/cost-management-billing/)

---

*Draft status: the structure, objectives, and section summaries of this chapter are complete. Full prose, Python listings, and screenshots are written progressively and verified against the service versions in Appendix G. Last updated December 2026.*

**Next:** Part II begins with Chapter 5, where you engineer prompts and structured outputs for the assistant.
