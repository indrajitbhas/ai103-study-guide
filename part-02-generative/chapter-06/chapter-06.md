---
chapter: 6
title: "Prepare Information for Retrieval"
part: "Part II — Build Grounded Generative Applications"
exam_domains: ['Implement information extraction solutions (10–15%)', 'Plan and manage an Azure AI solution (25–30%)']
last_updated: "December 2026"
skills_baseline: "April 16, 2026"
---

# Chapter 6: Prepare Information for Retrieval

> **Exam domain(s):** Implement information extraction solutions (10–15%); Plan and manage an Azure AI solution (25–30%)  
> **Skills baseline:** Microsoft AI-103 skills measured as of April 16, 2026  
> **Last updated:** December 2026

Retrieval quality is decided long before a user asks a question. This chapter focuses on ingestion: collecting content, extracting text and layout, chunking, enriching, embedding, and indexing it in Azure AI Search. You will learn to choose a retrieval approach, design an index schema with the right fields and vector profiles, use built-in and custom skills, and monitor ingestion quality so that problems are caught before they reach users.

## Learning Objectives

By the end of this chapter, you will be able to:

1. Choose an indexing and retrieval approach for text, scanned documents, images, audio, and video.
2. Design an Azure AI Search index with searchable, filterable, and vector fields.
3. Build an ingestion pipeline with OCR, layout extraction, chunking, enrichment, and embedding.
4. Implement built-in and custom skills to enrich content during indexing.
5. Monitor ingestion quality and index health.

## Exam Objectives in Focus

This chapter supports the following areas of the published skills outline (paraphrased; always confirm against the current official study guide):

- Ingesting and indexing documents, images, audio, and video
- Implementing enrichment with built-in or custom skills for text, images, and layout
- Configuring a RAG ingestion flow, including OCR
- Choosing a retrieval and indexing method
- Monitoring data ingestion quality and search index health

## What You Will Build

Tidewater stores policies in PDFs, scanned bills of lading, FAQ pages, and recorded training calls. You will build an ingestion pipeline that pulls these sources from Blob Storage, extracts text and layout, splits content into semantically coherent chunks, generates embeddings, enriches each chunk with metadata such as document type and region, and writes everything to a hybrid-ready search index.

![Figure 6.1: Ingestion pipeline from raw sources to a hybrid search index](images/fig-06-1-ingestion-pipeline.svg)

*Figure 6.1: Ingestion pipeline from raw sources to a hybrid search index*

## 6.1 Choose a Retrieval Strategy

This section compares keyword, vector, hybrid, and semantic-ranked retrieval and explains when each excels. You will also compare integrated vectorization in Azure AI Search, agentic retrieval, and custom ingestion code, and learn how to choose among them based on control, maintenance, and cost.

We discuss multimodal content: when to convert images, audio, and video to text descriptions or transcripts, and when to index multimodal embeddings directly.

## 6.2 Design the Index Schema

An index schema is a contract. Here you design fields for content, title, source URL, page number, document type, security groups, and vectors, with appropriate attributes—searchable, filterable, facetable, retrievable, sortable.

You will configure vector search profiles, algorithms such as HNSW, vector dimensions matching your embedding model, and vector compression options that reduce storage cost.

![Figure 6.2: Field categories in a retrieval index](images/fig-06-2-index-schema.svg)

*Figure 6.2: Field categories in a retrieval index*

## 6.3 Extract, Chunk, and Embed Content

This section builds the core pipeline: OCR and layout extraction for scanned documents, conversion to markdown that preserves headings and tables, chunking by structure or token count with overlap, and embedding generation.

You will measure how chunk size and overlap affect retrieval recall and answer quality, and learn why preserving section headings in each chunk dramatically improves grounding.

## 6.4 Enrich Content with Skills

Indexers and skillsets add intelligence during ingestion. This section uses built-in skills for OCR, text splitting, language detection, entity recognition, image analysis, and embeddings, plus a custom web API skill that tags documents with Tidewater-specific categories.

You will understand the enrichment tree, output field mappings, knowledge stores, and incremental enrichment caching.

## 6.5 Monitor Ingestion Quality and Index Health

Bad ingestion produces bad answers. This section adds checks for empty chunks, OCR confidence, duplicate content, embedding failures, and indexer errors and warnings.

You will monitor indexer execution history, document counts, storage usage, and query latency, and set alerts for failures so that stale or incomplete indexes are detected quickly.

## Exam Tips

> **Tip:** Scanned PDFs need OCR before they are searchable—options that index the raw image without OCR or a vision step will miss the text.

> **Tip:** Vector field dimensions must match the embedding model's output dimensions exactly.

## Key Takeaways

- Retrieval quality is mostly determined at ingestion time.
- Design index fields deliberately: searchable for text, filterable for security and metadata, vectors for semantic similarity.
- Structure-aware chunking with headings preserved outperforms naive fixed-length splitting.
- Skillsets enrich content during indexing; custom skills add domain knowledge.
- Monitor indexer runs, document counts, and errors to catch stale or incomplete indexes.

## Further Reading

- [Azure AI Search documentation](https://learn.microsoft.com/azure/search/)
- [Vector search overview](https://learn.microsoft.com/azure/search/vector-search-overview)
- [AI enrichment and skillsets](https://learn.microsoft.com/azure/search/cognitive-search-concept-intro)

---

*Draft status: the structure, objectives, and section summaries of this chapter are complete. Full prose, Python listings, and screenshots are written progressively and verified against the service versions in Appendix G. Last updated December 2026.*

**Next:** Chapter 7 connects this index to the model and builds a complete retrieval-augmented generation application.
