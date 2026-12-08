# Chapter 10 Review Questions: Add Approvals and Reliable Execution

> **Last updated:** December 2026 · Questions are original, written by the author, and are not taken from any exam.

Answer each question before you check the answer key at the end of this file. Treat any question you miss, or guess correctly, as a signal to revisit the referenced section.

### Question 10.1

An agent can issue refunds. Company policy requires a manager to authorise refunds above a threshold. What should you implement?

- **A.** Post-hoc logging only
- **B.** An approval step that pauses execution until a manager decides
- **C.** A higher temperature
- **D.** Removing the refund tool entirely

### Question 10.2

Network retries are creating duplicate shipment orders. What is the standard fix?

- **A.** Use idempotency keys so repeated calls return the original result
- **B.** Disable retries
- **C.** Increase quota
- **D.** Use a larger model

### Question 10.3

Which information is essential in an audit record for an agent action?

- **A.** Only the final answer
- **B.** The model's temperature only
- **C.** The Azure region
- **D.** Requester, inputs and evidence, tool and arguments, approver, outcome, and versions

### Question 10.4

Which oversight mode fits a read-only shipment status lookup?

- **A.** Human-led
- **B.** Approval required
- **C.** Autonomous
- **D.** Disabled

### Question 10.5

An approval request has been pending for 48 hours. What should a well-designed workflow do?

- **A.** Approve automatically
- **B.** Escalate or time out according to a defined policy and inform the user
- **C.** Delete the conversation
- **D.** Retry the model call

---

## Answer Key and Explanations

**10.1 — Correct answer: B.** A human-in-the-loop approval enforces the policy before the action executes while preserving agent assistance.

**10.2 — Correct answer: A.** Idempotency keys make operations safe to repeat under at-least-once delivery.

**10.3 — Correct answer: D.** A complete audit trail allows the decision to be reconstructed and accountability assigned.

**10.4 — Correct answer: C.** Read-only, low-risk actions can safely run autonomously.

**10.5 — Correct answer: B.** Timeouts and escalation paths are part of robust approval design; silent auto-approval defeats oversight.
