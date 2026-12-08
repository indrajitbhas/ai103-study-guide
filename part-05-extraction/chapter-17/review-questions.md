# Chapter 17 Review Questions: Turn Documents into Usable Information

> **Last updated:** December 2026 · Questions are original, written by the author, and are not taken from any exam.

Answer each question before you check the answer key at the end of this file. Treat any question you miss, or guess correctly, as a signal to revisit the referenced section.

### Question 17.1

You must extract totals and vendor names from standard invoices quickly with minimal setup. What should you use first?

- **A.** A prebuilt invoice model
- **B.** A custom neural model trained on 500 samples
- **C.** Image generation
- **D.** Speech translation

### Question 17.2

Documents vary widely in layout and you need fields that require light inference (for example, 'is this hazardous cargo?'). What fits best?

- **A.** Keyword search
- **B.** Text-to-speech
- **C.** Rate limiting
- **D.** Content Understanding analyzer with generated or classified fields

### Question 17.3

Why convert documents to markdown before indexing for RAG?

- **A.** Markdown is smaller than JSON
- **B.** It encrypts content
- **C.** It preserves structure such as headings and tables, improving chunking and grounding
- **D.** It removes the need for embeddings

### Question 17.4

Extracted line items do not sum to the stated total. What should the pipeline do?

- **A.** Accept the document
- **B.** Flag it via business-rule validation and route it to human review
- **C.** Delete the document
- **D.** Increase temperature

### Question 17.5

Which information allows a user to verify where an extracted value came from?

- **A.** Grounding or source location metadata
- **B.** The deployment name
- **C.** The quota
- **D.** The model temperature

---

## Answer Key and Explanations

**17.1 — Correct answer: A.** Prebuilt models handle common document types without training.

**17.2 — Correct answer: D.** Content Understanding supports extraction, generation, and classification of fields across variable layouts.

**17.3 — Correct answer: C.** Structural cues help chunking and give the model clearer context.

**17.4 — Correct answer: B.** Rule validation catches inconsistencies that confidence scores alone may miss.

**17.5 — Correct answer: A.** Grounding metadata links each field to its page and region in the source document.
