# Chapter 12 Exercises: Observe and Diagnose Deployed Agents

> **Last updated:** December 2026 · Labs use Python 3.11+ and the package versions listed in Appendix G.

These hands-on exercises reinforce the chapter. Run them in a dedicated resource group so that cleanup is a single operation, and review the cost notes in Appendix C before you start. Every lab is written for keyless (Microsoft Entra ID) authentication through `DefaultAzureCredential` unless a step states otherwise.

## Exercise 12.1: Instrument and Explore Traces

**Objective:** Enable tracing and locate a slow step and an expensive prompt.

**Estimated time:** 50 minutes

**Prerequisites:**

- Application Insights connected to the Foundry project
- `azure-monitor-opentelemetry` installed

### Steps

1. Enable OpenTelemetry tracing in the Policy Copilot and Shipment Agent.
2. Run the Chapter 8 dataset through the agent to generate traces.
3. Find the slowest span type and the most token-intensive request.
4. Write a KQL query that reports tokens per conversation by agent.
5. Pin the query results to a workbook.

### Expected Results

- Traces visible in the Foundry portal and Application Insights.
- A workbook showing tokens and latency per conversation.

### Cleanup

- Reduce sampling or disable content capture if not needed.

## Exercise 12.2: Evaluate Agent Behaviour and Set Alerts

**Objective:** Score agent runs with agent evaluators and alert on drift.

**Estimated time:** 45 minutes

**Prerequisites:**

- Completed Exercise 12.1

### Steps

1. Run intent resolution, tool-call accuracy, and task adherence evaluators on 20 traced conversations.
2. Identify the conversation category with the lowest tool-call accuracy and inspect its traces.
3. Fix the root cause (for example, an ambiguous tool description) and re-evaluate.
4. Create an alert when groundedness on sampled traffic drops below your threshold.

### Expected Results

- Improved tool-call accuracy after the fix.
- An active alert rule for quality drift.

### Cleanup

- Disable alert rules in non-production environments when finished.
