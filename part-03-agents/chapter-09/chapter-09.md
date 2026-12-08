---
chapter: 9
title: "Give an Agent a Role, Tools, and Boundaries"
part: "Part III — Develop Controlled Agent Workflows"
exam_domains: ['Implement generative AI and agentic solutions (30–35%)', 'Plan and manage an Azure AI solution (25–30%)']
last_updated: "December 2026"
skills_baseline: "April 16, 2026"
---

# Chapter 9: Give an Agent a Role, Tools, and Boundaries

> **Exam domain(s):** Implement generative AI and agentic solutions (30–35%); Plan and manage an Azure AI solution (25–30%)  
> **Skills baseline:** Microsoft AI-103 skills measured as of April 16, 2026  
> **Last updated:** December 2026

An agent is a model that can decide which actions to take to reach a goal. That autonomy is powerful and risky in equal measure. This chapter shows you how to build a well-behaved agent with Foundry Agent Service: define its role and goals, choose a conversation-tracking approach, design tool schemas, integrate retrieval and custom functions, and set boundaries so the agent stays within its intended scope.

## Learning Objectives

By the end of this chapter, you will be able to:

1. Define an agent's role, goals, instructions, and scope boundaries.
2. Choose a conversation-tracking and memory approach for multi-turn interactions.
3. Design clear, minimal tool schemas for function calling.
4. Integrate built-in tools (search, code interpreter, file search) and custom functions into an agent.
5. Constrain agent behaviour with tool-access controls and refusal rules.

## Exam Objectives in Focus

This chapter supports the following areas of the published skills outline (paraphrased; always confirm against the current official study guide):

- Defining agent roles, goals, conversation tracking, and tool schemas
- Building agents that integrate retrieval, function calling, and conversation memory
- Integrating agent tools, including APIs, knowledge stores, search, content understanding, and custom functions
- Choosing memory, tool, and knowledge integration services for agents

## What You Will Build

You will build "Tidewater Shipment Agent," which helps customers track shipments, explains delivery policies using the knowledge index, and opens damage claims. It has three tools: `get_shipment_status` (read-only API), `search_policies` (Azure AI Search), and `open_claim` (write action). By the end of the chapter, the agent can hold a multi-turn conversation, call the right tool with valid arguments, and refuse out-of-scope requests.

![Figure 9.1: The reason–act–observe loop of a tool-using agent](images/fig-09-1-agent-loop.svg)

*Figure 9.1: The reason–act–observe loop of a tool-using agent*

## 9.1 What Makes an Agent Different

This section contrasts single-call applications, deterministic workflows, and agents. You will learn the agent loop— reason, select tool, act, observe—and the components Foundry Agent Service manages: agents, conversations or threads, runs, messages, and tool calls.

We discuss when an agent is the right choice and when a predefined workflow is safer and cheaper, a distinction the exam probes through scenario questions.

## 9.2 Role, Goals, and Instructions

Agent instructions function like a job description. This section writes instructions that state purpose, audience, allowed actions, prohibited actions, escalation rules, and tone, then tests them against off-topic and adversarial inputs.

You will learn to keep instructions concise and to move volatile facts into knowledge sources rather than embedding them in instructions.

![Figure 9.2: The Tidewater Shipment Agent and its tools](images/fig-09-2-agent-tools.svg)

*Figure 9.2: The Tidewater Shipment Agent and its tools*

## 9.3 Conversation State and Memory

This section explains server-managed conversation history, client-managed history, summarisation of long conversations, and long-term memory that persists user preferences across sessions.

You will weigh privacy, cost, and accuracy trade-offs and implement retention policies that delete conversation data when it is no longer needed.

## 9.4 Design and Integrate Tools

Tools are described to the model by name, description, and JSON schema. This section shows how to write schemas that are unambiguous, minimise optional parameters, and validate arguments before execution.

You will integrate built-in tools such as file search, Azure AI Search, code interpreter, and OpenAPI-defined APIs, as well as custom Python functions, and compare their security and operational characteristics. Model Context Protocol (MCP) servers are introduced as a standard way to expose tools.

## 9.5 Boundaries and Tool-Access Controls

Boundaries keep agents safe. This section limits the tool set per agent, applies per-tool identities and allow-lists, caps iterations, and requires confirmation before write actions.

You will also handle tool errors gracefully so the agent explains failures rather than retrying endlessly or inventing results.

## Exam Tips

> **Tip:** If a scenario needs a fixed, auditable sequence of steps, a workflow is usually preferable to a free-form agent.

> **Tip:** Tool descriptions matter: vague names and descriptions are a common reason agents call the wrong tool.

## Key Takeaways

- Agents loop through reasoning, tool selection, action, and observation.
- Instructions define role, scope, allowed actions, and escalation rules.
- Choose conversation and memory strategies with privacy and cost in mind.
- Clear, minimal tool schemas with server-side validation drive reliable function calling.
- Restrict tools per agent and require confirmation for consequential actions.

## Further Reading

- [Foundry Agent Service overview](https://learn.microsoft.com/azure/ai-foundry/agents/overview)
- [Function calling](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling)
- [Tools for Foundry agents](https://learn.microsoft.com/azure/ai-foundry/agents/how-to/tools/overview)

---

*Draft status: the structure, objectives, and section summaries of this chapter are complete. Full prose, Python listings, and screenshots are written progressively and verified against the service versions in Appendix G. Last updated December 2026.*

**Next:** Chapter 10 adds human approval and reliable execution to the agent's consequential actions.
