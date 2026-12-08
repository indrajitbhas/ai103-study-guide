# Chapter 7 Exercises: Build and Troubleshoot Retrieval-Augmented Generation

> **Last updated:** December 2026 · Labs use Python 3.11+ and the package versions listed in Appendix G.

These hands-on exercises reinforce the chapter. Run them in a dedicated resource group so that cleanup is a single operation, and review the cost notes in Appendix C before you start. Every lab is written for keyless (Microsoft Entra ID) authentication through `DefaultAzureCredential` unless a step states otherwise.

## Exercise 7.1: Build the Policy Copilot

**Objective:** Implement a cited, security-trimmed RAG endpoint in Python.

**Estimated time:** 75 minutes

**Prerequisites:**

- Index from Chapter 6
- Chat deployment
- `fastapi`, `uvicorn`, `azure-search-documents`, `openai` installed

### Steps

1. Implement `retrieve(question, groups)` that runs a hybrid query with semantic ranking and a security filter.
2. Implement `build_context(results, budget_tokens)` that orders passages and tags each with a source ID.
3. Write a grounding system prompt that requires citations in the form [doc-id:page].
4. Implement `validate_citations(answer, context_ids)` and flag any unknown IDs.
5. Expose `POST /ask` with FastAPI and test it with five questions, including one with no answer in the corpus.

### Expected Results

- Answers include valid citations.
- The unanswerable question returns a clear 'not found in the knowledge base' response.

### Cleanup

- Stop the local API server.

## Exercise 7.2: Diagnose Seeded RAG Defects

**Objective:** Use the troubleshooting ladder to find and fix three seeded defects.

**Estimated time:** 45 minutes

**Prerequisites:**

- Completed Exercise 7.1
- Defect scripts in `labs/ch07/defects/`

### Steps

1. Run `inject_defects.py`, which removes a document, shrinks the top-K value, and truncates context.
2. For each failing test question, walk the ladder and record the stage where it fails.
3. Apply the minimal fix for each defect.
4. Re-run the test set and confirm all questions pass.

### Expected Results

- Each defect correctly attributed to its pipeline stage and fixed.

### Cleanup

- Run `inject_defects.py --revert`.
