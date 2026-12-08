# Chapter 12 Review Questions: Observe and Diagnose Deployed Agents

> **Last updated:** December 2026 · Questions are original, written by the author, and are not taken from any exam.

Answer each question before you check the answer key at the end of this file. Treat any question you miss, or guess correctly, as a signal to revisit the referenced section.

### Question 12.1

Users report slow responses. Which capability shows exactly which step of the agent run is slow?

- **A.** Budget alerts
- **B.** Content filters
- **C.** Semantic ranking
- **D.** Distributed tracing with per-span latency

### Question 12.2

Groundedness scores drop after a policy document update. What monitoring practice detects this quickly?

- **A.** Annual manual review
- **B.** Increasing quota
- **C.** Continuous evaluation on sampled production traffic with alerts
- **D.** Disabling tracing

### Question 12.3

Which evaluator assesses whether an agent invoked the correct tools with correct parameters?

- **A.** Fluency
- **B.** Tool-call accuracy
- **C.** BLEU
- **D.** Coherence

### Question 12.4

Privacy rules prohibit storing customer message text in logs. How should tracing be configured?

- **A.** Keep tracing but disable or redact message content capture
- **B.** Disable all tracing
- **C.** Store messages in a public blob
- **D.** Log only to the console

### Question 12.5

Costs doubled after a release. What is the most direct way to find the cause?

- **A.** Change regions
- **B.** Rebuild the search index
- **C.** Lower temperature
- **D.** Analyse token usage per prompt version and agent from traces

---

## Answer Key and Explanations

**12.1 — Correct answer: D.** Tracing records spans for each step, revealing where time is spent.

**12.2 — Correct answer: C.** Continuous evaluation surfaces quality drift soon after it occurs.

**12.3 — Correct answer: B.** Tool-call accuracy evaluates the appropriateness and correctness of tool invocations.

**12.4 — Correct answer: A.** Tracing can retain structure, timings, and token counts while omitting or redacting content.

**12.5 — Correct answer: D.** Token analytics by version and component pinpoints which change increased consumption.
