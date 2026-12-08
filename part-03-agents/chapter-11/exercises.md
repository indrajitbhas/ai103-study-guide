# Chapter 11 Exercises: Orchestrate Multiple Agents and Models

> **Last updated:** December 2026 · Labs use Python 3.11+ and the package versions listed in Appendix G.

These hands-on exercises reinforce the chapter. Run them in a dedicated resource group so that cleanup is a single operation, and review the cost notes in Appendix C before you start. Every lab is written for keyless (Microsoft Entra ID) authentication through `DefaultAzureCredential` unless a step states otherwise.

## Exercise 11.1: Build a Triage Agent with Connected Specialists

**Objective:** Route requests from a triage agent to specialised agents.

**Estimated time:** 70 minutes

**Prerequisites:**

- Shipment and claims agents from Chapters 9–10

### Steps

1. Create a customs agent with access to a sample trade-document index.
2. Create a triage agent whose instructions describe when to delegate to each specialist.
3. Register the specialists as connected agents (tools) of the triage agent.
4. Test ten mixed requests and record which specialist handled each.
5. Inspect traces to see delegation calls and token usage per agent.

### Expected Results

- At least nine of ten requests routed to the correct specialist.

### Cleanup

- Delete test conversations.

## Exercise 11.2: Add a Model Router and a Rules Engine

**Objective:** Reduce cost with routing and guarantee exact compensation calculations.

**Estimated time:** 45 minutes

**Prerequisites:**

- Completed Exercise 11.1
- A small model deployment and a reasoning model deployment

### Steps

1. Implement a classifier that labels requests as simple or complex.
2. Route simple requests to the small model and complex ones to the reasoning model.
3. Implement `calculate_compensation` as a Python rules function and expose it as a tool.
4. Compare cost and quality on the Chapter 8 dataset with and without routing.

### Expected Results

- Lower average cost per request with no significant quality loss.
- Compensation amounts computed exactly by code.

### Cleanup

- Delete the extra deployments if no longer needed.
