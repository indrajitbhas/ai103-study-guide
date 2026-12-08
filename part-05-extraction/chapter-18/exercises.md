# Chapter 18 Exercises: Apply Responsible AI Throughout the Lifecycle

> **Last updated:** December 2026 · Labs use Python 3.11+ and the package versions listed in Appendix G.

These hands-on exercises reinforce the chapter. Run them in a dedicated resource group so that cleanup is a single operation, and review the cost notes in Appendix C before you start. Every lab is written for keyless (Microsoft Entra ID) authentication through `DefaultAzureCredential` unless a step states otherwise.

## Exercise 18.1: Configure Guardrails for Two Audiences

**Objective:** Apply different content-filter policies to internal and customer-facing deployments.

**Estimated time:** 50 minutes

**Prerequisites:**

- Two chat deployments (internal and public)

### Steps

1. Create a strict policy for the public deployment, enabling prompt shields and protected-material detection.
2. Create a policy for the internal deployment appropriate to employee use.
3. Add a blocklist containing competitor product codes that must never be generated.
4. Run the adversarial test set and record which inputs are blocked by which control.
5. Update the application to return a friendly message when content is filtered.

### Expected Results

- Each deployment enforces its own policy.
- A table mapping attacks to the control that stopped them.

### Cleanup

- Remove test blocklists if not needed.

## Exercise 18.2: Assemble a Responsible AI Evidence Pack

**Objective:** Produce the documents a risk committee needs to approve expansion.

**Estimated time:** 60 minutes

**Prerequisites:**

- Results from Chapters 8, 10, and 12

### Steps

1. Complete the impact assessment template.
2. Attach the latest quality and safety evaluation reports.
3. Export sample audit records for approved and rejected claims.
4. Write a one-page transparency note for customers.
5. List open risks, owners, and review dates.

### Expected Results

- A complete evidence pack in `labs/ch18/evidence/`.

### Cleanup

- None.
