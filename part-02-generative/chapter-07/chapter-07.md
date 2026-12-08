---
chapter: 7
title: "Build and Troubleshoot Retrieval-Augmented Generation"
part: "Part II — Build Grounded Generative Applications"
exam_domains: ['Implement generative AI and agentic solutions (30–35%)', 'Implement information extraction solutions (10–15%)']
last_updated: "December 2026"
skills_baseline: "April 16, 2026"
---

# Chapter 7: Build and Troubleshoot Retrieval-Augmented Generation

> **Exam domain(s):** Implement generative AI and agentic solutions (30–35%); Implement information extraction solutions (10–15%)  
> **Skills baseline:** Microsoft AI-103 skills measured as of April 16, 2026  
> **Last updated:** December 2026

Retrieval-augmented generation (RAG) grounds model answers in your own content. This chapter builds a RAG application end to end: query understanding, hybrid and semantic retrieval, context assembly, grounded generation with citations, and connection of the retrieval pipeline to agent tools. Just as important, it teaches a systematic method for troubleshooting the many ways RAG can fail—from retrieval misses to fabricated citations.

## Learning Objectives

By the end of this chapter, you will be able to:

1. Implement a RAG pipeline that retrieves, assembles context, and generates cited answers.
2. Configure keyword, vector, hybrid, and semantic ranking and compare their relevance.
3. Apply query rewriting and filters to improve retrieval precision.
4. Connect a retrieval pipeline to an agent as a knowledge tool.
5. Diagnose RAG failures by isolating retrieval, context, and generation problems.

## Exam Objectives in Focus

This chapter supports the following areas of the published skills outline (paraphrased; always confirm against the current official study guide):

- Implementing RAG in an application
- Configuring semantic, hybrid, and vector search for grounding
- Connecting retrieval pipelines directly to workflows and agent tools
- Monitoring grounding quality and relevance performance

## What You Will Build

You will build Tidewater's "Policy Copilot," a Python web API that answers employee and customer questions using the index from Chapter 6. Every answer includes citations to source documents and page numbers, respects the caller's security groups, and says "I don't know" when the knowledge base does not contain the answer. You will then expose the same retrieval capability to an agent as a search tool.

![Figure 7.1: The stages of a retrieval-augmented generation request](images/fig-07-1-rag-lifecycle.svg)

*Figure 7.1: The stages of a retrieval-augmented generation request*

## 7.1 The RAG Request Lifecycle

This section walks through a single request: receive the question, optionally rewrite it, retrieve candidates, rerank, select and order passages within a token budget, build the grounded prompt, generate, and post-process citations.

You will see where latency and cost accumulate at each stage and which stages are worth caching.

## 7.2 Retrieval Modes and Relevance Tuning

Here you run the same questions through keyword, vector, hybrid (with reciprocal rank fusion), and hybrid plus semantic ranker, and compare results using a labelled relevance set.

The section covers scoring profiles, filters, the number of results to retrieve versus pass to the model, and query rewriting for conversational follow-ups such as "what about for Spain?"

![Figure 7.2: Diagnose RAG failures from the bottom up](images/fig-07-2-rag-troubleshooting.svg)

*Figure 7.2: Diagnose RAG failures from the bottom up*

## 7.3 Grounded Generation with Citations

This section designs the grounding prompt: instructions to answer only from sources, citation format, refusal when information is missing, and handling of conflicting sources.

You will implement citation validation that checks every cited source actually appears in the retrieved context—a practical defence against fabricated references.

## 7.4 Retrieval as an Agent Tool

Agents can call retrieval as a tool rather than receiving context up front. This section connects Azure AI Search to an agent in Foundry Agent Service, compares tool-based retrieval with classic RAG, and explains agentic retrieval that plans multiple sub-queries.

You will learn when a fixed pipeline is preferable for predictability and when agentic retrieval improves answers to complex, multi-part questions.

## 7.5 A Troubleshooting Playbook for RAG

RAG failures fall into recognisable categories: the content is not indexed, the right chunk is not retrieved, the chunk is retrieved but truncated, or the model ignores or misreads it. This section provides a decision tree and diagnostic scripts for each category.

You will practise on seeded defects, using traces to locate the failing stage and applying targeted fixes instead of rewriting prompts blindly.

## Exam Tips

> **Tip:** Hybrid search combines keyword and vector results; adding the semantic ranker reorders the top results using a language-understanding model.

> **Tip:** If the right document exists but is never retrieved, fix retrieval (chunking, fields, query) before touching the generation prompt.

## Key Takeaways

- RAG quality depends on retrieval first and generation second.
- Hybrid retrieval plus semantic ranking is a strong default for enterprise content.
- Instruct the model to answer only from sources, cite them, and admit when information is missing.
- Retrieval can be a fixed pipeline step or an agent tool; choose based on predictability and query complexity.
- Troubleshoot by isolating which stage failed, using traces and labelled test questions.

## Further Reading

- [Retrieval-augmented generation in Azure AI Search](https://learn.microsoft.com/azure/search/retrieval-augmented-generation-overview)
- [Hybrid search](https://learn.microsoft.com/azure/search/hybrid-search-overview)
- [Semantic ranking](https://learn.microsoft.com/azure/search/semantic-search-overview)

---

*Draft status: the structure, objectives, and section summaries of this chapter are complete. Full prose, Python listings, and screenshots are written progressively and verified against the service versions in Appendix G. Last updated December 2026.*

**Next:** Chapter 8 measures quality systematically with evaluators so improvements are evidence-based.
