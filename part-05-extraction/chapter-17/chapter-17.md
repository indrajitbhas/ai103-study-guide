---
chapter: 17
title: "Turn Documents into Usable Information"
part: "Part V — Extract Information and Govern the Complete System"
exam_domains: ['Implement information extraction solutions (10–15%)']
last_updated: "December 2026"
skills_baseline: "April 16, 2026"
---

# Chapter 17: Turn Documents into Usable Information

> **Exam domain(s):** Implement information extraction solutions (10–15%)  
> **Skills baseline:** Microsoft AI-103 skills measured as of April 16, 2026  
> **Last updated:** December 2026

Invoices, bills of lading, customs declarations, and contracts drive business processes, yet they arrive as PDFs, scans, and photos. This chapter shows how to convert them into clean, structured, grounded information using multimodal pipelines that combine OCR, layout analysis, and field extraction. You will build Content Understanding analyzers that output structured JSON or markdown for agents and RAG, and compare them with Document Intelligence models.

## Learning Objectives

By the end of this chapter, you will be able to:

1. Extract text, layout, tables, and fields with OCR and layout analysis.
2. Build Content Understanding analyzers that produce structured fields and markdown output.
3. Choose between Content Understanding, Document Intelligence prebuilt models, and custom models.
4. Produce clean, grounded document representations for agents and RAG pipelines.
5. Validate extracted data with confidence scores and human review.

## Exam Objectives in Focus

This chapter supports the following areas of the published skills outline (paraphrased; always confirm against the current official study guide):

- Extracting information with multimodal pipelines combining OCR, layout analysis, and field extraction
- Producing clean, grounded representations for agents and RAG with Content Understanding
- Implementing analyzers that generate structured or markdown outputs for downstream reasoning

## What You Will Build

Tidewater processes thousands of bills of lading and customs invoices each week, many of them scanned at different depots. You will build a document pipeline that classifies incoming files, extracts shipper, consignee, container numbers, line items, and totals, converts each document to markdown for the knowledge index, and routes low-confidence fields to a human reviewer before the data reaches the ERP system or the agents.

![Figure 17.1: Multimodal document extraction with human review](images/fig-17-1-document-pipeline.svg)

*Figure 17.1: Multimodal document extraction with human review*

## 17.1 Document Processing Building Blocks

This section explains OCR, layout analysis (paragraphs, tables, selection marks, reading order), and field extraction, and how they combine in modern multimodal pipelines.

You will compare outputs from layout models and generative analyzers on the same documents.

## 17.2 Content Understanding Analyzers

Here you define analyzers with field schemas, descriptions, and extraction methods (extract, generate, classify). You will produce both structured JSON and markdown representations.

You will learn how confidence and grounding information link each field to its location in the source.

![Figure 17.2: Decision layers for selecting a document-processing service](images/fig-17-2-service-choice.svg)

*Figure 17.2: Decision layers for selecting a document-processing service*

## 17.3 Choosing the Right Document Service

This section compares Content Understanding with Document Intelligence prebuilt models (invoices, receipts, IDs), custom extraction models, and classification models, using a decision table based on document variability and required precision.

You will consider cost, throughput, and the number of labelled samples required.

## 17.4 Feeding Agents and RAG

Clean document representations improve downstream reasoning. This section converts documents to markdown that preserves headings and tables, indexes them for retrieval, and exposes extraction as an agent tool.

You will see how grounding metadata supports citations back to the exact page and region.

## 17.5 Validation and Human Review

The final section applies confidence thresholds, business-rule validation (for example, line items summing to totals), and a review interface for exceptions.

You will measure straight-through processing rate and field-level accuracy over time.

## Exam Tips

> **Tip:** For standard document types such as invoices and receipts, prebuilt models are often the quickest correct answer; highly variable layouts with custom fields point toward Content Understanding or custom models.

> **Tip:** Markdown output preserves structure (headings, tables) that improves chunking and grounding for RAG.

## Key Takeaways

- Modern document pipelines combine OCR, layout, and field extraction.
- Content Understanding analyzers produce structured JSON and markdown with grounding.
- Choose services based on document variability, precision needs, and labelled data.
- Markdown representations improve RAG chunking and citations.
- Confidence thresholds and rule validation route exceptions to human review.

## Further Reading

- [Azure Content Understanding overview](https://learn.microsoft.com/azure/ai-services/content-understanding/overview)
- [Azure AI Document Intelligence documentation](https://learn.microsoft.com/azure/ai-services/document-intelligence/)
- [Document Intelligence layout model](https://learn.microsoft.com/azure/ai-services/document-intelligence/prebuilt/layout)

---

*Draft status: the structure, objectives, and section summaries of this chapter are complete. Full prose, Python listings, and screenshots are written progressively and verified against the service versions in Appendix G. Last updated December 2026.*

**Next:** Chapter 18 applies responsible AI across the whole lifecycle of the solution.
