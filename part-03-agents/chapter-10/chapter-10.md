---
chapter: 10
title: "Add Approvals and Reliable Execution"
part: "Part III — Develop Controlled Agent Workflows"
exam_domains: ['Implement generative AI and agentic solutions (30–35%)', 'Plan and manage an Azure AI solution (25–30%)']
last_updated: "December 2026"
skills_baseline: "April 16, 2026"
---

# Chapter 10: Add Approvals and Reliable Execution

> **Exam domain(s):** Implement generative AI and agentic solutions (30–35%); Plan and manage an Azure AI solution (25–30%)  
> **Skills baseline:** Microsoft AI-103 skills measured as of April 16, 2026  
> **Last updated:** December 2026

Autonomy without oversight is a liability. This chapter adds human-in-the-loop approvals, oversight modes, and reliability patterns to the Shipment Agent. You will design semiautonomous workflows in which the agent proposes and a person approves, implement idempotent and resumable actions, and record an audit trail that links every action to its trigger, approver, and evidence.

## Learning Objectives

By the end of this chapter, you will be able to:

1. Choose an oversight mode—fully autonomous, semiautonomous, or human-led—based on risk.
2. Implement approval steps that pause execution and resume after a human decision.
3. Make agent actions idempotent, retryable, and resumable after failures.
4. Record provenance and audit logs for every consequential action.

## Exam Objectives in Focus

This chapter supports the following areas of the published skills outline (paraphrased; always confirm against the current official study guide):

- Building autonomous or semiautonomous workflows with safeguards and approval flow controls
- Implementing auditing through trace logging, provenance metadata, and approval workflows
- Governing agent behaviour with oversight modes, constraints, and tool-access controls

## What You Will Build

Tidewater policy says claims above €500 require a supervisor's approval. You will modify the `open_claim` flow so that the agent prepares the claim, a supervisor approves or rejects it through a simple review queue, and the agent completes or cancels the action. You will also make the claim submission idempotent so that network retries never create duplicate claims.

![Figure 10.1: A semiautonomous claim flow with supervisor approval](images/fig-10-1-approval-flow.svg)

*Figure 10.1: A semiautonomous claim flow with supervisor approval*

## 10.1 Risk-Based Oversight Modes

This section introduces a risk matrix that classifies actions by reversibility, financial impact, and data sensitivity, and maps each class to an oversight mode. Low-risk reads run autonomously; high-risk writes require approval.

You will document oversight decisions per tool and see how they relate to responsible-AI accountability principles.

## 10.2 Implement Approval Workflows

Here you implement a pause-and-resume pattern: the agent emits a proposed action, the workflow stores it with full context, notifies an approver, and resumes on decision. You will compare implementing this in agent workflows, in Durable Functions, and in Logic Apps.

The section covers approval timeouts, escalation, and how to present proposed actions to approvers clearly enough for an informed decision.

![Figure 10.2: Oversight modes mapped to action risk](images/fig-10-2-oversight-modes.svg)

*Figure 10.2: Oversight modes mapped to action risk*

## 10.3 Reliable Execution Patterns

Distributed systems fail. This section applies idempotency keys, retries with backoff, compensation steps, and checkpointing so that long-running agent tasks survive restarts and partial failures.

You will learn the difference between at-least-once and exactly-once semantics and how to design tools that tolerate duplicate calls.

## 10.4 Provenance, Audit, and Accountability

Every consequential action should answer: who asked, what the agent saw, which tool it called with what arguments, who approved, and what happened. This section designs an audit record and stores it alongside traces.

You will attach provenance metadata—source documents, model version, prompt version—to outputs so decisions can be reconstructed later.

## Exam Tips

> **Tip:** High-impact, irreversible actions in a scenario call for human approval; look for answers that pause execution rather than log after the fact.

> **Tip:** Idempotency keys are the standard answer to 'retries create duplicate records'.

## Key Takeaways

- Match oversight to risk: autonomous for safe reads, approval for consequential writes.
- Approval workflows pause, persist context, notify, and resume on decision.
- Idempotency and checkpointing make agent actions safe to retry.
- Audit records link requester, evidence, tool call, approver, and outcome.

## Further Reading

- [Durable Functions human interaction pattern](https://learn.microsoft.com/azure/azure-functions/durable/durable-functions-overview)
- [Responsible AI practices for Microsoft Foundry](https://learn.microsoft.com/azure/ai-foundry/responsible-use-of-ai-overview)
- [Foundry Agent Service: workflows](https://learn.microsoft.com/azure/ai-foundry/agents/concepts/workflow)

---

*Draft status: the structure, objectives, and section summaries of this chapter are complete. Full prose, Python listings, and screenshots are written progressively and verified against the service versions in Appendix G. Last updated December 2026.*

**Next:** Chapter 11 coordinates several specialised agents and models to handle more complex work.
