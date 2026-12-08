# Chapter 9 Review Questions: Give an Agent a Role, Tools, and Boundaries

> **Last updated:** December 2026 · Questions are original, written by the author, and are not taken from any exam.

Answer each question before you check the answer key at the end of this file. Treat any question you miss, or guess correctly, as a signal to revisit the referenced section.

### Question 9.1

A process must always execute five steps in the same order with full auditability. Which approach is most suitable?

- **A.** A deterministic workflow, optionally calling models within steps
- **B.** A free-form autonomous agent
- **C.** A single prompt with all steps
- **D.** A multi-agent debate

### Question 9.2

An agent frequently calls `search_policies` when it should call `get_shipment_status`. What should you improve first?

- **A.** Model temperature
- **B.** Search index replicas
- **C.** Budget alerts
- **D.** Tool names, descriptions, and parameter schemas

### Question 9.3

Where should frequently changing policy details be placed?

- **A.** In the agent instructions
- **B.** In the tool name
- **C.** In a knowledge source the agent retrieves from
- **D.** In the deployment name

### Question 9.4

Why validate tool arguments on the server even when a JSON schema is supplied to the model?

- **A.** Schemas are ignored by models
- **B.** Model output is untrusted input and may still contain invalid or malicious values
- **C.** Validation reduces token cost
- **D.** It is required for streaming

### Question 9.5

Which control most directly prevents an agent from looping indefinitely between tools?

- **A.** A maximum tool-call or iteration limit per run
- **B.** A larger model
- **C.** Semantic ranking
- **D.** Private endpoints

---

## Answer Key and Explanations

**9.1 — Correct answer: A.** Fixed, auditable sequences are best implemented as workflows; agents suit open-ended tasks that require dynamic tool selection.

**9.2 — Correct answer: D.** The model selects tools from their descriptions and schemas; ambiguity there causes wrong selections.

**9.3 — Correct answer: C.** Knowledge sources can be updated without editing instructions and keep instructions concise.

**9.4 — Correct answer: B.** Defence in depth requires treating model-generated arguments as untrusted before executing actions.

**9.5 — Correct answer: A.** Iteration limits bound execution and cost and force the agent to respond or escalate.
