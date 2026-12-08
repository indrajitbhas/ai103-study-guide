# Chapter 6 Review Questions: Prepare Information for Retrieval

> **Last updated:** December 2026 · Questions are original, written by the author, and are not taken from any exam.

Answer each question before you check the answer key at the end of this file. Treat any question you miss, or guess correctly, as a signal to revisit the referenced section.

### Question 6.1

Scanned delivery receipts are uploaded as image-only PDFs. Searches return no results from them. What is missing?

- **A.** A semantic configuration
- **B.** OCR in the ingestion pipeline
- **C.** A larger vector dimension
- **D.** A higher temperature

### Question 6.2

Index creation fails because vector field dimensions do not match. What must the dimensions equal?

- **A.** The embedding model's output dimensions
- **B.** The number of documents
- **C.** The chunk size in tokens
- **D.** The number of replicas

### Question 6.3

Which field attribute is required to restrict results by a user's security group?

- **A.** Searchable
- **B.** Sortable
- **C.** Facetable only
- **D.** Filterable

### Question 6.4

You want to tag chunks with company-specific categories during indexing. What should you add?

- **A.** A larger chat model
- **B.** A provisioned deployment
- **C.** A custom web API skill in the skillset
- **D.** A content filter

### Question 6.5

Users report answers based on outdated policies. Which monitoring signal should you check first?

- **A.** Model temperature
- **B.** Indexer execution history and last successful run
- **C.** Prompt length
- **D.** Budget alerts

---

## Answer Key and Explanations

**6.1 — Correct answer: B.** Image-only PDFs contain no extractable text until OCR is applied during ingestion.

**6.2 — Correct answer: A.** Vector fields must be declared with exactly the dimensionality produced by the embedding model.

**6.3 — Correct answer: D.** Security trimming uses filters, so the group field must be filterable.

**6.4 — Correct answer: C.** Custom skills let you call your own code during enrichment to add domain-specific metadata.

**6.5 — Correct answer: B.** Stale answers often stem from failed or unscheduled indexer runs; execution history shows when content was last refreshed.
