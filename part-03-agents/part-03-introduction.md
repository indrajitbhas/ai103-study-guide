# Part III — Develop Controlled Agent Workflows

> **Primary exam domain(s):** Implement generative AI and agentic solutions (30–35%); Plan and manage an Azure AI solution (25–30%)  
> **Last updated:** December 2026

![Part III opener](../assets/images/parts/part-03-opener.svg)

## What This Part Covers

Part III moves from answering questions to taking actions. Agents choose tools, call APIs, and change records, which makes control and visibility essential. You will build agents with Foundry Agent Service, add human approvals and reliable execution, orchestrate several agents and models, and make them observable in production.

## How the Chapters Connect

**Chapter 9** gives an agent a role, tools, memory, and boundaries. **Chapter 10** adds approval workflows, idempotency, and audit trails for consequential actions. **Chapter 11** splits work among specialised agents, routes across models, and delegates exact logic to rules engines. **Chapter 12** instruments agents with tracing, token analytics, safety signals, and agent evaluators so problems are found and fixed quickly. Together these chapters show how to give agents useful autonomy without losing control.

## Chapters in This Part

| Chapter | Title | Focus |
|---|---|---|
| 9 | [Give an Agent a Role, Tools, and Boundaries](chapter-09/chapter-09.md) | Define an agent's role, goals, instructions, and scope boundaries. |
| 10 | [Add Approvals and Reliable Execution](chapter-10/chapter-10.md) | Choose an oversight mode—fully autonomous, semiautonomous, or human-led—based on risk. |
| 11 | [Orchestrate Multiple Agents and Models](chapter-11/chapter-11.md) | Compare multi-agent orchestration patterns and choose one for a scenario. |
| 12 | [Observe and Diagnose Deployed Agents](chapter-12/chapter-12.md) | Instrument applications and agents with OpenTelemetry tracing. |

## Before You Begin

- Complete the prerequisites in Appendix B and the lab setup in Appendix C.
- Keep your Tidewater Logistics lab environment from previous parts; each part builds on the last.
- Review the tested versions in Appendix G—cloud services change frequently, and screenshots or parameter names may differ slightly from what you see.
