# Chapter 17 Exercises: Turn Documents into Usable Information

> **Last updated:** December 2026 · Labs use Python 3.11+ and the package versions listed in Appendix G.

These hands-on exercises reinforce the chapter. Run them in a dedicated resource group so that cleanup is a single operation, and review the cost notes in Appendix C before you start. Every lab is written for keyless (Microsoft Entra ID) authentication through `DefaultAzureCredential` unless a step states otherwise.

## Exercise 17.1: Build a Bill of Lading Analyzer

**Objective:** Extract structured fields and markdown from scanned bills of lading.

**Estimated time:** 60 minutes

**Prerequisites:**

- A Content Understanding-enabled Foundry resource
- Sample documents in `labs/ch17/docs/`

### Steps

1. Define an analyzer schema with shipper, consignee, container numbers (array), line items (table), and total weight.
2. Add field descriptions that explain formats and synonyms.
3. Analyse the samples and save JSON and markdown outputs.
4. Compare extracted values with the provided ground truth and compute field-level accuracy.
5. Inspect the grounding information for one field and locate it in the source.

### Expected Results

- Field accuracy above 90% on the samples.
- Markdown files ready for indexing.

### Cleanup

- Delete the analyzer if you will not reuse it.

## Exercise 17.2: Add Validation and Review Routing

**Objective:** Route low-confidence or inconsistent documents to human review.

**Estimated time:** 40 minutes

**Prerequisites:**

- Completed Exercise 17.1

### Steps

1. Set a confidence threshold per field.
2. Validate that line-item weights sum to the total weight.
3. Write failing documents to a review queue with reasons.
4. Report straight-through processing rate for the batch.

### Expected Results

- Inconsistent documents routed with clear reasons.

### Cleanup

- Clear the review queue.

**Stretch goal:** Compare the same documents with a Document Intelligence prebuilt or custom model and record differences.
