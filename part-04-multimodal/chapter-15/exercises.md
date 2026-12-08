# Chapter 15 Exercises: Extract Meaning from Text

> **Last updated:** December 2026 · Labs use Python 3.11+ and the package versions listed in Appendix G.

These hands-on exercises reinforce the chapter. Run them in a dedicated resource group so that cleanup is a single operation, and review the cost notes in Appendix C before you start. Every lab is written for keyless (Microsoft Entra ID) authentication through `DefaultAzureCredential` unless a step states otherwise.

## Exercise 15.1: Redact, Extract, and Score Customer Emails

**Objective:** Build a pipeline combining prebuilt language features and an LLM.

**Estimated time:** 55 minutes

**Prerequisites:**

- An Azure AI Language-enabled Foundry resource
- Sample emails in English, Spanish, and Portuguese

### Steps

1. Detect the language of each email.
2. Redact PII using the PII detection feature and store the redacted text.
3. Extract entities with prebuilt NER and with an LLM structured output; compare results.
4. Score sentiment and assign an urgency level.
5. Produce a JSON ticket per email.

### Expected Results

- Redacted text with no personal data.
- A comparison of NER versus LLM extraction quality.

### Cleanup

- None.

## Exercise 15.2: Compare Translation Approaches

**Objective:** Translate replies with Azure Translator and an LLM and compare quality.

**Estimated time:** 40 minutes

**Prerequisites:**

- Azure Translator access
- A glossary file `labs/ch15/glossary.tsv`

### Steps

1. Translate five agent replies to Spanish and Portuguese with Azure Translator using the glossary.
2. Translate the same replies with an LLM, instructing it to keep a polite, formal tone.
3. Ask a bilingual reviewer (or a judge model) to score accuracy, terminology, and tone.
4. Record cost and latency per approach and write a recommendation.

### Expected Results

- A scored comparison and a recommended translation strategy.

### Cleanup

- None.
