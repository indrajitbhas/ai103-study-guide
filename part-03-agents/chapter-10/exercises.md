# Chapter 10 Exercises: Add Approvals and Reliable Execution

> **Last updated:** December 2026 · Labs use Python 3.11+ and the package versions listed in Appendix G.

These hands-on exercises reinforce the chapter. Run them in a dedicated resource group so that cleanup is a single operation, and review the cost notes in Appendix C before you start. Every lab is written for keyless (Microsoft Entra ID) authentication through `DefaultAzureCredential` unless a step states otherwise.

## Exercise 10.1: Add a Supervisor Approval Step

**Objective:** Pause high-value claims for approval and resume on decision.

**Estimated time:** 60 minutes

**Prerequisites:**

- Shipment Agent from Chapter 9
- Azure Storage table or Cosmos DB for proposals

### Steps

1. Modify `open_claim` to return a `pending_approval` status when the amount exceeds €500.
2. Persist the proposal with conversation ID, arguments, evidence, and a unique proposal ID.
3. Build a minimal review CLI (`labs/ch10/review.py`) that lists, approves, or rejects proposals.
4. On approval, execute the claim and post the outcome back into the conversation.
5. Test a €200 claim (autonomous) and a €900 claim (approval required).

### Expected Results

- Low-value claims complete immediately; high-value claims wait for approval.
- The customer is informed of the pending status.

### Cleanup

- Clear the proposals table.

## Exercise 10.2: Make Claim Submission Idempotent

**Objective:** Ensure retries never create duplicate claims.

**Estimated time:** 30 minutes

**Prerequisites:**

- Completed Exercise 10.1

### Steps

1. Generate an idempotency key from conversation ID and proposal ID.
2. Store processed keys and return the original result for duplicates.
3. Simulate a timeout after submission and retry three times.
4. Confirm exactly one claim exists and the audit log shows three attempts.

### Expected Results

- Exactly one claim created despite retries.

### Cleanup

- Delete test claims.
