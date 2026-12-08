# Chapter 4 Review Questions: Plan Capacity, Deployment, and Operating Costs

> **Last updated:** December 2026 · Questions are original, written by the author, and are not taken from any exam.

Answer each question before you check the answer key at the end of this file. Treat any question you miss, or guess correctly, as a signal to revisit the referenced section.

### Question 4.1

Your deployment returns HTTP 429 during peak hours. What should the client do first?

- **A.** Increase temperature
- **B.** Switch to an image model
- **C.** Disable content filtering
- **D.** Retry with exponential backoff, honouring the retry-after header

### Question 4.2

A nightly job summarises 2 million documents and has no latency requirement. Which deployment option is most cost-effective?

- **A.** Provisioned throughput
- **B.** Standard with high TPM
- **C.** Global batch
- **D.** A real-time audio deployment

### Question 4.3

Which factor most directly increases token consumption per request?

- **A.** The deployment name
- **B.** Long system prompts and large retrieved context
- **C.** The number of resource tags
- **D.** Using managed identity

### Question 4.4

Traffic is steady at a high baseline with occasional peaks. Which pattern balances cost and reliability?

- **A.** Provisioned throughput for baseline with spillover to standard for peaks
- **B.** Standard deployment only
- **C.** Batch only
- **D.** Multiple projects with no quota

### Question 4.5

An agent uses up to eight model calls per user turn. Which control limits runaway cost?

- **A.** A larger context window
- **B.** Disabling logging
- **C.** Increasing top_p
- **D.** A maximum iteration or tool-call limit per run

---

## Answer Key and Explanations

**4.1 — Correct answer: D.** 429 indicates rate limiting. Backoff that honours retry-after is the correct client behaviour; longer-term fixes include more quota or load distribution.

**4.2 — Correct answer: C.** Batch deployments process large asynchronous workloads at a discount when results are not needed immediately.

**4.3 — Correct answer: B.** Tokens are counted for both prompt and completion. Large instructions and retrieved passages inflate prompt tokens.

**4.4 — Correct answer: A.** Provisioned capacity covers predictable baseline load economically, while standard deployments absorb peaks.

**4.5 — Correct answer: D.** Capping iterations prevents loops and bounds the number of calls and tokens per turn.
