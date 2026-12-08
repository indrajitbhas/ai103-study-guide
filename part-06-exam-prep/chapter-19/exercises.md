# Chapter 19 Exercises: Complete the Capstone

> **Last updated:** December 2026 · Labs use Python 3.11+ and the package versions listed in Appendix G.

These hands-on exercises reinforce the chapter. Run them in a dedicated resource group so that cleanup is a single operation, and review the cost notes in Appendix C before you start. Every lab is written for keyless (Microsoft Entra ID) authentication through `DefaultAzureCredential` unless a step states otherwise.

## Exercise 19.1: Capstone Milestones 1–4: Core Platform

**Objective:** Integrate ingestion, grounded Q&A, agents, and document and vision tools.

**Estimated time:** 4–6 hours

**Prerequisites:**

- Completed labs from Chapters 2–17
- Capstone starter repository in `labs/ch19/`

### Steps

1. Re-run infrastructure deployment for a clean `capstone` environment.
2. Ingest the full capstone corpus and verify index quality metrics.
3. Deploy the Policy Copilot and pass its acceptance tests.
4. Register document extraction and photo analysis as agent tools.
5. Run the integrated scenario test for a text-only claim.

### Expected Results

- All milestone 1–4 acceptance tests pass.

### Cleanup

- Keep resources for milestones 5–8.

## Exercise 19.2: Capstone Milestones 5–8: Voice, Orchestration, and Go-Live

**Objective:** Complete the platform and produce the solution review.

**Estimated time:** 4–6 hours

**Prerequisites:**

- Completed Exercise 19.1

### Steps

1. Add the voice front end and multilingual replies.
2. Implement the orchestrator with approval for high-value claims.
3. Deploy through CI/CD with evaluation gates.
4. Run load, quality, and safety tests and capture dashboards.
5. Prepare and rehearse the 10-minute solution review.

### Expected Results

- The end-to-end scenario completes with traces, evaluations, and an audit trail.
- A solution review deck and evidence pack.

### Cleanup

- Delete the capstone resource group when finished: `az group delete --name rg-tidewater-capstone --yes --no-wait`.
