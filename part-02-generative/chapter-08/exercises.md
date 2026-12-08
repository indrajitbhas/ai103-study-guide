# Chapter 8 Exercises: Evaluate and Improve Application Quality

> **Last updated:** December 2026 · Labs use Python 3.11+ and the package versions listed in Appendix G.

These hands-on exercises reinforce the chapter. Run them in a dedicated resource group so that cleanup is a single operation, and review the cost notes in Appendix C before you start. Every lab is written for keyless (Microsoft Entra ID) authentication through `DefaultAzureCredential` unless a step states otherwise.

## Exercise 8.1: Run a Quality and Safety Evaluation

**Objective:** Evaluate the Policy Copilot with built-in evaluators and analyse failures.

**Estimated time:** 60 minutes

**Prerequisites:**

- Policy Copilot from Chapter 7
- `azure-ai-evaluation` installed
- Dataset `labs/ch08/eval.jsonl`

### Steps

1. Generate responses for all dataset questions and save query, response, and context to JSONL.
2. Configure groundedness, relevance, and coherence evaluators with your chat deployment as the judge model.
3. Run the evaluation and log results to your Foundry project.
4. Sort rows by lowest groundedness and categorise the top ten failures.
5. Run a content-safety evaluation on the same responses.

### Expected Results

- Evaluation results visible in the Foundry portal.
- A categorised list of the most common failure types.

### Cleanup

- None; keep results for comparison.

## Exercise 8.2: Improve and Gate

**Objective:** Implement fixes, demonstrate improvement, and add a CI gate.

**Estimated time:** 45 minutes

**Prerequisites:**

- Completed Exercise 8.1

### Steps

1. Apply two fixes targeting the largest failure categories (for example, chunk headings and refusal instructions).
2. Re-run the evaluation and compare averages and per-row changes.
3. Add `scripts/eval_gate.py` that exits non-zero when average groundedness is below your threshold.
4. Call the gate from the CI workflow and open a pull request to observe the check.

### Expected Results

- Measurable improvement in groundedness.
- A failing CI check when the threshold is not met.

### Cleanup

- None.

**Stretch goal:** Run the AI red teaming agent against the copilot and add the top attack categories to your dataset.
