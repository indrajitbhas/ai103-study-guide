# Chapter 5 Review Questions: Engineer Prompts and Structured Responses

> **Last updated:** December 2026 · Questions are original, written by the author, and are not taken from any exam.

Answer each question before you check the answer key at the end of this file. Treat any question you miss, or guess correctly, as a signal to revisit the referenced section.

### Question 5.1

An extraction endpoint occasionally returns malformed JSON that breaks the ticketing system. What is the most reliable fix?

- **A.** Use structured outputs with a strict JSON schema and validate the result
- **B.** Raise temperature
- **C.** Add 'please return JSON' to the user message
- **D.** Use a larger context window

### Question 5.2

Which parameter setting best suits deterministic field extraction?

- **A.** Temperature 1.2
- **B.** presence_penalty 2.0
- **C.** max_tokens 1
- **D.** Temperature near 0

### Question 5.3

What is the main cost of adding a self-critique loop to every request?

- **A.** It disables content filters
- **B.** It prevents structured outputs
- **C.** Additional latency and token usage
- **D.** It requires fine-tuning

### Question 5.4

Why should retrieved documents be wrapped in clear delimiters inside a prompt?

- **A.** To reduce storage costs
- **B.** To help the model distinguish untrusted context from instructions
- **C.** To increase temperature
- **D.** To enable streaming

### Question 5.5

A team edits prompts directly in production and cannot explain a quality drop. Which practice would have prevented this?

- **A.** Versioning prompts in source control with evaluation results per version
- **B.** Using API keys
- **C.** Increasing quota
- **D.** Using a global deployment

---

## Answer Key and Explanations

**5.1 — Correct answer: A.** Schema-enforced structured outputs constrain the model's output to valid JSON matching the schema; validation catches remaining content issues.

**5.2 — Correct answer: D.** Low temperature reduces randomness, producing more consistent outputs for extraction and classification.

**5.3 — Correct answer: C.** Each critique and revision is an additional model call, increasing latency and cost. Use it where the quality gain justifies it.

**5.4 — Correct answer: B.** Delimiters signal that enclosed text is data rather than instructions, which improves grounding and helps mitigate injection.

**5.5 — Correct answer: A.** Versioned prompts with attached evaluation evidence make regressions detectable and reversible.
