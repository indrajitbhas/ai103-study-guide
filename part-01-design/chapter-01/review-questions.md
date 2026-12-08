# Chapter 1 Review Questions: From Business Requirement to AI Architecture

> **Last updated:** December 2026 · Questions are original, written by the author, and are not taken from any exam.

Answer each question before you check the answer key at the end of this file. Treat any question you miss, or guess correctly, as a signal to revisit the referenced section.

### Question 1.1

Tidewater needs to label 200,000 short shipment notes per day into one of eight fixed categories with sub-second latency. Which approach should you evaluate first?

- **A.** A small language model or a custom text classification capability
- **B.** A frontier reasoning model with a long system prompt
- **C.** An image generation model
- **D.** A multi-agent workflow with a planner agent

### Question 1.2

Which artifact best captures why a team chose one model over another, including the date of the decision?

- **A.** A task inventory
- **B.** A Bicep template
- **C.** A content filter configuration
- **D.** An architecture decision record

### Question 1.3

A requirement states: 'Reject a claim automatically if the invoice total exceeds the policy limit.' What is the most appropriate implementation?

- **A.** Ask an LLM to compare the numbers
- **B.** Use a multimodal model to read the policy each time
- **C.** Use a deterministic business rule after the values are extracted
- **D.** Use speech-to-text

### Question 1.4

You must answer customer questions using Tidewater's internal shipping policies, which change monthly. Which Foundry capability most directly addresses this?

- **A.** Fine-tuning a model every month
- **B.** Grounding the model through retrieval from an indexed knowledge source
- **C.** Increasing the model temperature
- **D.** Using a larger context window only

### Question 1.5

Why should success criteria be defined per task rather than for the whole application?

- **A.** Because smaller tasks can be evaluated, monitored, and optimised independently
- **B.** Because Azure billing requires it
- **C.** Because the exam forbids end-to-end metrics
- **D.** Because models cannot handle more than one task

---

## Answer Key and Explanations

**1.1 — Correct answer: A.** The task is narrow, high-volume, and latency-sensitive. Smaller or specialised models usually meet the quality bar at far lower cost and latency than a frontier reasoning model, and a multi-agent design adds unnecessary complexity.

**1.2 — Correct answer: D.** An ADR records context, options, decision, consequences, and date. That makes it the right place to justify model choices that may need to be revisited as services evolve.

**1.3 — Correct answer: C.** Once the totals are extracted, the comparison is exact and deterministic. Using an LLM for arithmetic policy checks adds cost and the risk of inconsistent results.

**1.4 — Correct answer: B.** Retrieval-augmented generation grounds responses in current documents without retraining. Fine-tuning is better for style or format than for fast-changing facts.

**1.5 — Correct answer: A.** Task-level metrics make evaluation tractable and allow you to assign the right model, prompt, and monitoring to each task. End-to-end metrics remain useful but do not localise problems.
