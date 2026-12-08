# Chapter 7 Review Questions: Build and Troubleshoot Retrieval-Augmented Generation

> **Last updated:** December 2026 · Questions are original, written by the author, and are not taken from any exam.

Answer each question before you check the answer key at the end of this file. Treat any question you miss, or guess correctly, as a signal to revisit the referenced section.

### Question 7.1

Users ask about 'damaged pallets' but documents use 'broken skids'. Keyword search misses them. What helps most?

- **A.** Raise temperature
- **B.** Reduce top-K to 1
- **C.** Add vector search so semantic similarity is captured (hybrid retrieval)
- **D.** Disable the semantic ranker

### Question 7.2

The answer cites a document ID that was not in the retrieved context. What control detects this?

- **A.** Content filtering
- **B.** Citation validation against retrieved source IDs
- **C.** Rate limiting
- **D.** Prompt caching

### Question 7.3

A follow-up question 'And for Portugal?' returns irrelevant results. What should you implement?

- **A.** Query rewriting using conversation history
- **B.** A larger embedding dimension
- **C.** Batch deployment
- **D.** Document-level encryption

### Question 7.4

What does the semantic ranker do in Azure AI Search?

- **A.** Generates embeddings at index time
- **B.** Performs OCR
- **C.** Encrypts the index
- **D.** Reorders top results using a language-understanding model and can return captions

### Question 7.5

The correct chunk is retrieved at rank 2, but the model still answers incorrectly. Which stage should you investigate next?

- **A.** Ingestion
- **B.** Network configuration
- **C.** Context assembly and generation
- **D.** Quota

---

## Answer Key and Explanations

**7.1 — Correct answer: C.** Vector embeddings capture meaning beyond exact words; hybrid search combines this with keyword precision.

**7.2 — Correct answer: B.** Checking that every citation maps to retrieved context catches fabricated references.

**7.3 — Correct answer: A.** Rewriting the follow-up into a standalone query ('return policy for Portugal') gives the retriever the needed context.

**7.4 — Correct answer: D.** The semantic ranker reranks initial results for relevance and can extract captions and answers.

**7.5 — Correct answer: C.** Retrieval succeeded, so the issue lies in how context is assembled or how the model uses it.
