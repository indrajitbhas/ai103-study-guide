# Chapter 4 Exercises: Plan Capacity, Deployment, and Operating Costs

> **Last updated:** December 2026 · Labs use Python 3.11+ and the package versions listed in Appendix G.

These hands-on exercises reinforce the chapter. Run them in a dedicated resource group so that cleanup is a single operation, and review the cost notes in Appendix C before you start. Every lab is written for keyless (Microsoft Entra ID) authentication through `DefaultAzureCredential` unless a step states otherwise.

## Exercise 4.1: Estimate Tokens and Size Quota

**Objective:** Translate a workload forecast into TPM requirements and a deployment decision.

**Estimated time:** 45 minutes

**Prerequisites:**

- The workload forecast in `labs/ch04/forecast.csv`
- Python 3.11+ with `tiktoken` installed

### Steps

1. Count tokens for five representative Tidewater conversations using `tiktoken`.
2. Calculate average prompt and completion tokens per turn and turns per conversation.
3. Compute required TPM for average and peak hours with a 30% safety margin.
4. Compare monthly cost for standard versus provisioned deployment using the current pricing page (record the date you checked).
5. Write a short recommendation in `labs/ch04/capacity-decision.md`.

### Expected Results

- A TPM estimate for average and peak load.
- A dated recommendation for the deployment type.

### Cleanup

- No Azure resources are created.

## Exercise 4.2: Observe and Handle Throttling

**Objective:** Trigger rate limiting in a controlled way and implement backoff.

**Estimated time:** 40 minutes

**Prerequisites:**

- A chat deployment with a deliberately low TPM allocation (for example, 1K TPM)

### Steps

1. Run `labs/ch04/load_test.py` with 20 concurrent requests and observe 429 responses.
2. Inspect the response headers for remaining tokens, remaining requests, and retry-after values.
3. Add exponential backoff with jitter using the `tenacity` library.
4. Re-run the test and compare success rate and total duration.
5. Create an Azure budget with an alert at 80% of a small monthly amount.

### Expected Results

- Throttling is observed and then handled without user-visible failures.
- A budget alert configured on the resource group.

### Cleanup

- Restore the deployment's TPM allocation or delete the test deployment.
