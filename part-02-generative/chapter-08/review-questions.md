# Chapter 8 Review Questions: Evaluate and Improve Application Quality

> **Last updated:** December 2026 · Questions are original, written by the author, and are not taken from any exam.

Answer each question before you check the answer key at the end of this file. Treat any question you miss, or guess correctly, as a signal to revisit the referenced section.

### Question 8.1

Answers sound fluent but include facts not present in the retrieved documents. Which metric best captures this?

- **A.** Fluency
- **B.** BLEU
- **C.** Latency
- **D.** Groundedness

### Question 8.2

An answer is fully supported by the context but does not address the user's question. Which metric is low?

- **A.** Groundedness
- **B.** Coherence
- **C.** Relevance
- **D.** Throughput

### Question 8.3

Why should evaluation be added to a CI/CD pipeline?

- **A.** To reduce token costs
- **B.** To block changes that regress quality or safety before deployment
- **C.** To replace monitoring
- **D.** To generate embeddings

### Question 8.4

Which approach generates adversarial prompts automatically to probe an application's safety?

- **A.** Automated red teaming
- **B.** Semantic ranking
- **C.** Provisioned throughput
- **D.** Index projections

### Question 8.5

The average groundedness score is acceptable, yet customers report serious errors. What should you do?

- **A.** Trust the average
- **B.** Increase temperature
- **C.** Remove the dataset
- **D.** Inspect low-scoring rows and segment results by category

---

## Answer Key and Explanations

**8.1 — Correct answer: D.** Groundedness evaluates whether the response is supported by the provided context, making it the primary fabrication signal.

**8.2 — Correct answer: C.** Relevance measures whether the response addresses the query, independently of whether it is grounded.

**8.3 — Correct answer: B.** Automated evaluation gates provide objective quality control for each change.

**8.4 — Correct answer: A.** Automated red teaming systematically generates attacks to uncover safety weaknesses.

**8.5 — Correct answer: D.** Averages hide severe failures in specific categories; row-level and segmented analysis reveals them.
