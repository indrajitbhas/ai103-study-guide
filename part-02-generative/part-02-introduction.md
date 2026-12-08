# Part II — Build Grounded Generative Applications

> **Primary exam domain(s):** Implement generative AI and agentic solutions (30–35%); Implement information extraction solutions (10–15%)  
> **Last updated:** December 2026

![Part II opener](../assets/images/parts/part-02-opener.svg)

## What This Part Covers

Part II builds the first user-facing capability: a generative assistant that answers questions accurately using Tidewater's own knowledge. You will learn to communicate precisely with models, prepare content for retrieval, combine retrieval with generation, and prove quality with evaluations. These skills sit at the heart of the exam's largest domain and the retrieval portion of information extraction.

## How the Chapters Connect

**Chapter 5** engineers prompts and structured outputs so the model behaves predictably. **Chapter 6** prepares documents for retrieval with OCR, chunking, enrichment, embeddings, and a hybrid-ready index. **Chapter 7** connects retrieval and generation into a cited, security-trimmed RAG application and teaches systematic troubleshooting. **Chapter 8** measures quality and safety with evaluators and turns results into CI/CD gates. Each chapter's output feeds the next: prompts become the grounding template, the index becomes the knowledge source, and the RAG app becomes the subject of evaluation.

## Chapters in This Part

| Chapter | Title | Focus |
|---|---|---|
| 5 | [Engineer Prompts and Structured Responses](chapter-05/chapter-05.md) | Design system messages that define role, scope, tone, and refusal behaviour. |
| 6 | [Prepare Information for Retrieval](chapter-06/chapter-06.md) | Choose an indexing and retrieval approach for text, scanned documents, images, audio, and video. |
| 7 | [Build and Troubleshoot Retrieval-Augmented Generation](chapter-07/chapter-07.md) | Implement a RAG pipeline that retrieves, assembles context, and generates cited answers. |
| 8 | [Evaluate and Improve Application Quality](chapter-08/chapter-08.md) | Build representative evaluation datasets, including edge cases and adversarial examples. |

## Before You Begin

- Complete the prerequisites in Appendix B and the lab setup in Appendix C.
- Keep your Tidewater Logistics lab environment from previous parts; each part builds on the last.
- Review the tested versions in Appendix G—cloud services change frequently, and screenshots or parameter names may differ slightly from what you see.
