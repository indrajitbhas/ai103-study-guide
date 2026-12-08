# Chapter 20 Review Questions: Make Architecture Decisions Under Constraints

> **Last updated:** December 2026 · Questions are original, written by the author, and are not taken from any exam.

Answer each question before you check the answer key at the end of this file. Treat any question you miss, or guess correctly, as a signal to revisit the referenced section.

### Question 20.1

A scenario requires grounding on HR documents so that employees only see documents for their department, with minimal custom code. What is the best approach?

- **A.** Separate model deployments per department
- **B.** Fine-tuning per department
- **C.** Content filters
- **D.** Azure AI Search with security filters or document-level access control on retrieval

### Question 20.2

A scenario must minimise cost for 10 million short classification requests per day with acceptable accuracy. Which option is preferred?

- **A.** Frontier reasoning model
- **B.** Multi-agent workflow
- **C.** Small model or prebuilt classification capability
- **D.** Image model

### Question 20.3

Which option is a typical distractor in security-related scenarios?

- **A.** Using managed identity
- **B.** Storing API keys in application configuration files
- **C.** Using private endpoints
- **D.** Assigning least-privilege roles

### Question 20.4

A scenario requires exact tax calculations within an agent conversation. What should you select?

- **A.** A deterministic function or rules engine tool
- **B.** Ask the model to calculate
- **C.** Increase reasoning effort
- **D.** Use translation

### Question 20.5

Two options both satisfy all functional requirements. One requires custom infrastructure; the other is a managed feature. Which does the exam typically prefer?

- **A.** The custom infrastructure
- **B.** Neither
- **C.** Whichever is newer
- **D.** The managed feature with less operational overhead

---

## Answer Key and Explanations

**20.1 — Correct answer: D.** Security trimming at retrieval ensures the model only receives authorised content.

**20.2 — Correct answer: C.** Smaller or prebuilt models meet narrow tasks at much lower cost.

**20.3 — Correct answer: B.** Embedding keys in configuration contradicts keyless best practice.

**20.4 — Correct answer: A.** Exact, auditable calculations belong in deterministic code.

**20.5 — Correct answer: D.** Managed features that meet requirements reduce operational burden and risk.
