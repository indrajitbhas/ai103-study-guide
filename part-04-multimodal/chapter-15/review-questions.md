# Chapter 15 Review Questions: Extract Meaning from Text

> **Last updated:** December 2026 · Questions are original, written by the author, and are not taken from any exam.

Answer each question before you check the answer key at the end of this file. Treat any question you miss, or guess correctly, as a signal to revisit the referenced section.

### Question 15.1

Customer emails must have personal data removed before being stored for analytics. What should you use?

- **A.** Image generation
- **B.** Semantic ranking
- **C.** PII detection and redaction in Azure AI Language
- **D.** Provisioned throughput

### Question 15.2

Translations must use company-approved terminology consistently across millions of documents. Which approach fits best?

- **A.** LLM translation with high temperature
- **B.** Azure Translator with a custom glossary
- **C.** Speech translation
- **D.** Manual translation only

### Question 15.3

A legal team needs summaries that follow a fixed compliance template. What should you do first?

- **A.** Use instructions, examples, and a structured output schema, then evaluate
- **B.** Fine-tune immediately
- **C.** Use sentiment analysis
- **D.** Increase quota

### Question 15.4

Which task is best handled by sentiment analysis with opinion mining?

- **A.** Translating a document
- **B.** Generating a banner
- **C.** Indexing PDFs
- **D.** Identifying that a customer is unhappy specifically about delivery time

### Question 15.5

When should an LLM be preferred over prebuilt NER for entity extraction?

- **A.** When entities are standard and volume is very high
- **B.** Never
- **C.** When entities are domain-specific and expressed in varied, contextual ways
- **D.** Only for translation

---

## Answer Key and Explanations

**15.1 — Correct answer: C.** PII detection identifies and redacts personal data consistently before storage.

**15.2 — Correct answer: B.** Translator with glossaries enforces consistent terminology at scale.

**15.3 — Correct answer: A.** Prompting with templates and schemas is the fastest, cheapest customisation; fine-tune only if evaluation shows it is needed.

**15.4 — Correct answer: D.** Opinion mining links sentiment to specific aspects such as delivery time.

**15.5 — Correct answer: C.** LLMs handle novel, contextual entity types flexibly; prebuilt NER is efficient for standard categories.
