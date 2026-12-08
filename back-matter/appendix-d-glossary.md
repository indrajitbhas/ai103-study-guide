# Appendix D: Glossary

> **Last updated:** December 2026 · Definitions are written independently by the author for this book.

## A

**Agent** — A software component in which a model decides which actions or tools to use, in a loop, to achieve a goal. *(Chapter 9)*

**Agentic retrieval** — A retrieval approach in which a model plans and executes multiple sub-queries against a search index to answer complex questions. *(Chapter 7)*

**Alt text** — A short textual alternative for an image that conveys its purpose to people using assistive technology. *(Chapter 13)*

**Analyzer** — In Content Understanding, a configured definition of what to extract or generate from a type of content. *(Chapter 13, 17)*

**Approval workflow** — A process that pauses an automated action until a person approves or rejects it. *(Chapter 10)*

**Architecture decision record (ADR)** — A short, dated document capturing a design decision, its context, options considered, and consequences. *(Chapter 1)*

## B

**Batch deployment** — A deployment type that processes large asynchronous workloads at lower cost without real-time latency guarantees. *(Chapter 4)*

## C

**Chunking** — Splitting documents into smaller passages for embedding and retrieval. *(Chapter 6)*

**Citation validation** — Checking that sources cited in a generated answer were actually present in the retrieved context. *(Chapter 7)*

**Content filter** — A runtime safety system that detects and acts on harmful content categories in model inputs and outputs. *(Chapter 18)*

**Content Understanding** — A Foundry Tool that analyzes documents, images, audio, and video to produce structured fields and markdown. *(Chapter 13, 17)*

**Control plane** — Operations that create, configure, or delete Azure resources. *(Chapter 3)*

## D

**Data plane** — Operations that use a resource's data or functionality, such as calling a model or querying an index. *(Chapter 3)*

**Data zone deployment** — A deployment type that processes data within a defined geographic zone while pooling capacity across regions in that zone. *(Chapter 2)*

**DefaultAzureCredential** — An Azure Identity class that tries a chain of credential sources to authenticate without hard-coded secrets. *(Chapter 2, 3)*

**Diarisation** — Identifying and labelling different speakers in an audio transcript. *(Chapter 16)*

## E

**Embedding** — A numeric vector representing the meaning of text, images, or other content, used for similarity search. *(Chapter 6)*

**Evaluator** — A function or model that scores application outputs on a quality or safety dimension. *(Chapter 8)*

## F

**Few-shot prompting** — Including a small number of examples in a prompt to demonstrate the desired output. *(Chapter 5)*

**Foundry project** — A workspace within a Foundry resource that holds agents, evaluations, files, and connections for a team or application. *(Chapter 2)*

**Foundry resource** — The top-level Azure resource for Microsoft Foundry, holding networking, quotas, and model deployments shared by projects. *(Chapter 2)*

**Foundry Tools** — Prebuilt AI capabilities in Microsoft Foundry such as Language, Translator, Speech, Vision, Document Intelligence, and Content Understanding. *(Chapter 1)*

**Function calling** — A model capability to return structured arguments for a developer-defined function rather than plain text. *(Chapter 9)*

## G

**Groundedness** — The degree to which a response is supported by the provided source context. *(Chapter 8)*

## H

**Handoff** — An orchestration pattern in which one agent transfers control of an interaction to another agent. *(Chapter 11)*

**Hybrid search** — Retrieval that combines keyword and vector search results, typically merged with reciprocal rank fusion. *(Chapter 7)*

## I

**Idempotency key** — A unique value that allows an operation to be retried safely without producing duplicate effects. *(Chapter 10)*

**Indexer** — An Azure AI Search component that pulls content from a data source, optionally enriches it, and writes it to an index. *(Chapter 6)*

**Indirect prompt injection** — Malicious instructions embedded in content the model processes, such as documents, emails, or images. *(Chapter 3, 14)*

**Inpainting** — Editing a selected region of an image, defined by a mask, according to a prompt. *(Chapter 14)*

## M

**Managed identity** — An Entra ID identity automatically managed by Azure for a resource, used for keyless authentication. *(Chapter 3)*

**Model router** — A component that selects which model handles a request based on complexity, cost, or other criteria. *(Chapter 11)*

**Multimodal model** — A model that accepts or produces more than one modality, such as text, images, and audio. *(Chapter 13)*

## O

**Observability** — The ability to understand system behaviour from traces, metrics, and logs. *(Chapter 12)*

**OCR** — Optical character recognition: converting text in images or scans into machine-readable text. *(Chapter 6, 17)*

**Oversight mode** — The degree of human involvement required for an agent action, from autonomous to human-led. *(Chapter 10)*

## P

**Private endpoint** — A network interface that connects privately to an Azure service over a virtual network. *(Chapter 3)*

**Prompt shields** — A safety capability that detects jailbreak attempts and indirect prompt attacks. *(Chapter 18)*

**Provenance** — Metadata describing the origin of an output, such as sources, model version, and prompt version. *(Chapter 10, 18)*

**Provisioned throughput** — Reserved model processing capacity purchased in units for predictable performance. *(Chapter 4)*

## Q

**Quota** — The maximum capacity, typically tokens per minute, available to a subscription for a model in a region. *(Chapter 4)*

## R

**RAG (retrieval-augmented generation)** — A pattern that retrieves relevant content and supplies it to a model to ground its response. *(Chapter 7)*

**Red teaming** — Systematically probing a system with adversarial inputs to discover safety weaknesses. *(Chapter 8)*

**Reflection** — A technique in which a model critiques and revises its own output against explicit criteria. *(Chapter 5)*

## S

**Semantic ranker** — An Azure AI Search capability that reorders top results using language understanding. *(Chapter 7)*

**Skillset** — A set of enrichment steps applied by an indexer during ingestion. *(Chapter 6)*

**Small language model (SLM)** — A compact language model that trades breadth of capability for lower cost and latency. *(Chapter 1)*

**SSML** — Speech Synthesis Markup Language, used to control pronunciation, pauses, and style in text-to-speech. *(Chapter 16)*

**Structured outputs** — A model feature that constrains responses to a supplied JSON schema. *(Chapter 5)*

## T

**Tokens per minute (TPM)** — The rate-limit unit for model deployments, counting prompt and completion tokens. *(Chapter 4)*

**Tool schema** — The name, description, and JSON parameter schema that describe a tool to a model. *(Chapter 9)*

**Trace** — A record of the spans that make up a single request or agent run. *(Chapter 12)*

## V

**Vector search** — Retrieval based on similarity between embedding vectors. *(Chapter 6, 7)*

## W

**Word error rate (WER)** — A speech recognition metric based on substitutions, deletions, and insertions relative to a reference. *(Chapter 16)*
