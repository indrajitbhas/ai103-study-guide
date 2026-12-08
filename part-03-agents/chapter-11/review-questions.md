# Chapter 11 Review Questions: Orchestrate Multiple Agents and Models

> **Last updated:** December 2026 · Questions are original, written by the author, and are not taken from any exam.

Answer each question before you check the answer key at the end of this file. Treat any question you miss, or guess correctly, as a signal to revisit the referenced section.

### Question 11.1

Three independent analyses must run on the same document and their results combined. Which pattern fits?

- **A.** Sequential
- **B.** Handoff
- **C.** Concurrent fan-out/fan-in
- **D.** Single agent with no tools

### Question 11.2

Compensation must be calculated exactly according to a published tariff. What is the best design?

- **A.** Ask the LLM to compute it
- **B.** Call a deterministic rules engine or function as a tool
- **C.** Use image generation
- **D.** Use a higher temperature

### Question 11.3

What is a primary drawback of adding more agents to a solution?

- **A.** Increased latency, token overhead, and debugging complexity
- **B.** Lower security
- **C.** No support for tools
- **D.** Inability to use RAG

### Question 11.4

How can a solution reduce cost when most user questions are simple?

- **A.** Send everything to the largest reasoning model
- **B.** Disable caching
- **C.** Increase max tokens
- **D.** Route simple requests to a smaller model and complex ones to a larger model

### Question 11.5

A support agent must transfer a conversation to a billing specialist agent, which then owns the conversation. Which pattern is this?

- **A.** Fan-out
- **B.** Batch
- **C.** Handoff
- **D.** Reflection

---

## Answer Key and Explanations

**11.1 — Correct answer: C.** Independent tasks can run in parallel and be aggregated, reducing latency.

**11.2 — Correct answer: B.** Deterministic code guarantees exact, auditable results; the LLM gathers inputs and explains outcomes.

**11.3 — Correct answer: A.** Each additional agent adds calls and coordination, increasing cost and complexity.

**11.4 — Correct answer: D.** Model routing matches request complexity to model capability and cost.

**11.5 — Correct answer: C.** Handoff transfers control of the interaction to another agent.
