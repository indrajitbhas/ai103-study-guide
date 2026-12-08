# Chapter NN Exercises: Chapter Title

> **Last updated:** December 2026 · Run every lab in a **non-production** subscription. Labs create billable resources.

## Exercise NN.1: Exercise Title

**Objective:** One sentence describing the outcome, mapped to a chapter learning objective.

**Prerequisites:**

- Azure subscription with permission to create resource groups (Contributor or higher)
- Python 3.11+ with the packages listed in `labs/chNN/requirements.txt` (or the book-wide `labs/requirements.txt`)
- Azure CLI signed in (`az login`) and the resources from earlier chapters, if required

**Estimated time:** 30–45 minutes · **Estimated cost:** under USD 1 if cleaned up the same day

### Steps

1. Describe the first action precisely (portal path, CLI command, or file to open).
2. Show code in fenced blocks with the language tag:

   ```python
   from azure.identity import DefaultAzureCredential
   credential = DefaultAzureCredential()
   ```

3. Tell the reader what to observe after each significant step.
4. Keep each step to a single action; split long procedures into sub-steps.

### Expected Results

- Concrete, verifiable outcome (console output, portal state, file produced, metric value).
- A screenshot or figure reference if the result is visual.

### Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| `AuthenticationFailed` / 401 | Missing role assignment | Assign the role listed in prerequisites and wait for propagation |

### Cleanup

```bash
az group delete --name rg-tidewater-chNN --yes --no-wait
```

State explicitly which resources must be **kept** for later chapters.
