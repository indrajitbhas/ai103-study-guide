---
chapter: 15
title: "Extract Meaning from Text"
part: "Part IV — Work with Images, Video, Text, and Speech"
exam_domains: ['Implement text analysis solutions (10–15%)']
last_updated: "December 2026"
skills_baseline: "April 16, 2026"
---

# Chapter 15: Extract Meaning from Text

> **Exam domain(s):** Implement text analysis solutions (10–15%)  
> **Skills baseline:** Microsoft AI-103 skills measured as of April 16, 2026  
> **Last updated:** December 2026

Text remains the most common enterprise data. This chapter shows how to extract entities, topics, summaries, sentiment, and structured data from text using both generative prompting and Foundry Tools such as Azure AI Language and Azure Translator. You will detect sensitive content, translate with dedicated services or LLM flows, and customise outputs for domain tasks such as compliance summarisation.

## Learning Objectives

By the end of this chapter, you will be able to:

1. Extract entities, key phrases, topics, and summaries using LLM prompting and Azure AI Language.
2. Detect sentiment, tone, safety issues, and personally identifiable information.
3. Translate text with Azure Translator and with LLM-powered translation flows, and choose between them.
4. Customise outputs for domain tasks such as compliance summaries and domain-specific extraction.

## Exam Objectives in Focus

This chapter supports the following areas of the published skills outline (paraphrased; always confirm against the current official study guide):

- Extracting entities, topics, summaries, and structured JSON with generative prompting and Foundry Tools
- Detecting sentiment, tone, safety issues, and sensitive content
- Translating text with Azure Translator or LLM-powered flows
- Customising language model outputs for domain tasks

## What You Will Build

Tidewater receives customer emails in English, Spanish, and Portuguese. You will build a text-processing service that detects language, redacts personal data, extracts shipment entities, scores sentiment and urgency, translates to English for agents and back to the customer's language for replies, and produces compliance summaries for the legal team.

![Figure 15.1: Text processing pipeline for multilingual customer emails](images/fig-15-1-text-pipeline.svg)

*Figure 15.1: Text processing pipeline for multilingual customer emails*

## 15.1 Choosing Between LLMs and Prebuilt Language Capabilities

This section compares prebuilt Azure AI Language features (NER, PII detection, sentiment, summarisation, key phrases) with generative prompting, weighing consistency, cost, latency, language coverage, and customisation.

You will develop a decision guide used throughout the chapter.

## 15.2 Entity, Topic, and Structured Extraction

Here you extract shipment numbers, dates, locations, and products using both prebuilt NER and LLM structured outputs, and measure precision and recall against labelled samples.

You will also cluster emails into topics and summarise threads.

![Figure 15.2: Factors for choosing between prebuilt language features and LLMs](images/fig-15-2-llm-vs-prebuilt.svg)

*Figure 15.2: Factors for choosing between prebuilt language features and LLMs*

## 15.3 Sentiment, Tone, Safety, and Sensitive Content

This section detects sentiment and opinion targets, classifies tone, screens for harmful content, and redacts PII before text reaches downstream systems or models.

You will discuss data minimisation and where in the pipeline redaction should occur.

## 15.4 Translation Strategies

Azure Translator provides fast, consistent translation with custom glossaries; LLM translation can adapt tone and context. This section implements both and compares quality, cost, and latency.

You will use document translation for files and design a hybrid approach that applies glossaries to LLM output.

## 15.5 Domain Customisation

The final section customises outputs for compliance summarisation and domain extraction using instructions, examples, custom models in Azure AI Language, and fine-tuning where justified.

You will evaluate customised outputs with domain experts and automated checks.

## Exam Tips

> **Tip:** Prebuilt PII detection and redaction is usually the intended answer when a scenario asks to remove personal data before processing.

> **Tip:** Azure Translator with custom glossaries suits consistent terminology at scale; LLM translation suits tone adaptation.

## Key Takeaways

- Prebuilt language features offer consistency and low cost; LLMs offer flexibility.
- Measure extraction quality with precision and recall on labelled data.
- Redact sensitive content early in the pipeline.
- Choose translation approaches by consistency, tone, cost, and glossary needs.
- Customise for domains with instructions, examples, and custom models before fine-tuning.

## Further Reading

- [Azure AI Language documentation](https://learn.microsoft.com/azure/ai-services/language-service/)
- [Azure Translator documentation](https://learn.microsoft.com/azure/ai-services/translator/)
- [PII detection in Azure AI Language](https://learn.microsoft.com/azure/ai-services/language-service/personally-identifiable-information/overview)

---

*Draft status: the structure, objectives, and section summaries of this chapter are complete. Full prose, Python listings, and screenshots are written progressively and verified against the service versions in Appendix G. Last updated December 2026.*

**Next:** Chapter 16 adds speech so customers and agents can talk to the assistant.
