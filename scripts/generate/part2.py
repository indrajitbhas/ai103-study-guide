PLAN = "Plan and manage an Azure AI solution (25–30%)"
GEN = "Implement generative AI and agentic solutions (30–35%)"
EXT = "Implement information extraction solutions (10–15%)"
L = "https://learn.microsoft.com/azure/"

CHAPTERS = [
dict(
num=5, title="Engineer Prompts and Structured Responses", domains=[GEN],
intro="""Prompts are the primary interface between your application and a model, and structured outputs are the contract
between the model and the rest of your code. This chapter treats prompt engineering as an engineering discipline: versioned,
tested, and measured. You will design system messages, use few-shot examples, tune generation parameters, request JSON that
conforms to a schema, and apply reflection and self-critique patterns that improve answer quality on difficult tasks.""",
objectives=[
"Design system messages that define role, scope, tone, and refusal behaviour.",
"Apply zero-shot, few-shot, and step-by-step prompting techniques and choose among them.",
"Tune generation parameters such as temperature, top_p, max tokens, and reasoning effort.",
"Produce schema-conformant JSON using structured outputs and validate it in Python.",
"Implement reflection and self-critique loops and evaluate whether they improve results.",
],
exam_refs=[
"Tuning generation behaviour through prompt engineering and model parameters",
"Implementing model reflection, chain-of-thought evaluations, and self-critique loops",
"Extracting structured JSON outputs with generative prompting",
],
scenario="""Tidewater's support assistant must answer politely, stay on shipping topics, refuse requests outside policy, and
return a JSON object that the ticketing system can ingest: intent, urgency, order number, and a draft reply. You will build a
prompt template library, a Pydantic schema for the response, and a small test harness that scores prompt variants on a
labelled set of customer emails.""",
sections=[
("Anatomy of an Effective Prompt",
"""This section breaks a prompt into system instructions, context, examples, the user request, and output format. You will
learn why clear role statements, explicit boundaries, and delimiters around untrusted content reduce both errors and
injection risk.""",
"""We also cover message roles in chat APIs and how instruction placement affects model behaviour, with before-and-after
examples from the Tidewater assistant."""),
("Prompting Techniques and When to Use Them",
"""Zero-shot prompts are cheap; few-shot prompts teach format and tone; decomposition prompts break a hard task into steps.
This section compares the techniques using the same support emails and measures their effect on accuracy and token cost.""",
"""You will learn how reasoning models change prompting practice—often needing less step-by-step instruction and more
precise goals—and how to avoid leaking internal reasoning into user-facing answers."""),
("Tune Generation Parameters",
"""Temperature, top_p, frequency and presence penalties, max output tokens, stop sequences, seed, and reasoning effort all
shape the output. This section explains each parameter with experiments that show its practical effect.""",
"""You will develop default parameter profiles for deterministic extraction, creative drafting, and conversational support,
and learn which parameters reasoning models support."""),
("Structured Outputs and Schema Validation",
"""Downstream systems need predictable data. This section uses JSON schema-based structured outputs and function definitions to
guarantee shape, and Pydantic models to validate content. You will handle refusals, missing fields, and enum violations.""",
"""We discuss the difference between JSON mode and strict schema enforcement, and design schemas that are easy for models to
satisfy—flat where possible, with descriptions on every field."""),
("Reflection, Self-Critique, and Prompt Versioning",
"""Reflection asks the model to review and improve its own draft against explicit criteria. This section implements a
generate-critique-revise loop, measures its benefit, and shows when the extra latency and cost are not worth it.""",
"""Finally, you will store prompts as versioned templates in source control (for example, Prompty files), attach evaluation
results to each version, and roll back when a change regresses quality."""),
],
tips=[
"Low temperature suits extraction and classification; higher temperature suits brainstorming. Questions about inconsistent JSON usually point to structured outputs, not temperature alone.",
"Self-critique loops improve quality but add latency and cost—expect scenario questions that ask you to weigh that trade-off.",
],
takeaways=[
"A good prompt states role, scope, context, examples, and output format explicitly.",
"Choose techniques by measuring them on a labelled set, not by intuition.",
"Parameter profiles should match the task: deterministic for extraction, freer for drafting.",
"Use schema-enforced structured outputs plus validation for any machine-consumed response.",
"Version prompts like code and attach evaluation evidence to every change.",
],
reading=[
("Prompt engineering techniques", L + "ai-foundry/openai/concepts/prompt-engineering"),
("Structured outputs", L + "ai-foundry/openai/how-to/structured-outputs"),
("Reasoning models", L + "ai-foundry/openai/how-to/reasoning"),
],
figures=[
dict(file="fig-05-1-prompt-anatomy.svg", kind="layers", title="Prompt anatomy",
     caption="The layers of a production prompt",
     nodes=["System message: role, scope, tone, refusal rules", "Grounding context (delimited, untrusted)", "Few-shot examples", "User request", "Output contract: JSON schema"]),
dict(file="fig-05-2-reflection-loop.svg", kind="flow", title="Generate–critique–revise",
     caption="A reflection loop with an explicit stopping rule",
     nodes=["Generate draft", "Critique against rubric", "Pass?", "Revise draft", "Return validated answer"]),
],
exercises=[
dict(title="Build a Prompt Template and Test Harness",
     objective="Compare three prompt variants on a labelled set of customer emails.",
     time="60 minutes",
     prereq=["Chat deployment from Chapter 2", "Sample emails in `labs/ch05/data/emails.jsonl`"],
     steps=[
        "Write a zero-shot system prompt that classifies intent and urgency.",
        "Create a few-shot variant with three labelled examples.",
        "Create a decomposition variant that first extracts facts, then classifies.",
        "Run all three variants over the 30 sample emails at temperature 0.",
        "Record accuracy, average prompt tokens, and average latency per variant.",
        "Commit the winning prompt to `prompts/support-triage.prompty` with its scores in the commit message.",
     ],
     expected=["A comparison table showing accuracy, tokens, and latency per variant.", "A versioned winning prompt."],
     cleanup=["No new Azure resources are created."]),
dict(title="Enforce a JSON Schema",
     objective="Return validated, schema-conformant ticket data from the model.",
     time="40 minutes",
     prereq=["Completed Exercise 5.1", "`pydantic` installed"],
     steps=[
        ("Define the ticket schema.", ("python", '''from enum import Enum
from pydantic import BaseModel, Field

class Urgency(str, Enum):
    low = "low"
    normal = "normal"
    high = "high"

class Ticket(BaseModel):
    intent: str = Field(description="Primary customer intent, e.g. 'delivery_status'")
    urgency: Urgency
    order_number: str | None = Field(description="Order number if present, else null")
    draft_reply: str''')),
        "Call the chat completion API with the schema as a strict structured-output response format.",
        "Parse the response into the `Ticket` model and log any validation errors.",
        "Send an email that contains no order number and confirm `order_number` is null rather than invented.",
        "Add a reflection step that checks the draft reply for policy compliance and revises it if needed.",
     ],
     expected=["Every response parses into a valid `Ticket`.", "Missing values are returned as null, not fabricated."],
     cleanup=["None required."]),
],
questions=[
("An extraction endpoint occasionally returns malformed JSON that breaks the ticketing system. What is the most reliable fix?",
 ["Raise temperature", "Use structured outputs with a strict JSON schema and validate the result", "Add 'please return JSON' to the user message", "Use a larger context window"],
 "B", "Schema-enforced structured outputs constrain the model's output to valid JSON matching the schema; validation catches remaining content issues."),
("Which parameter setting best suits deterministic field extraction?",
 ["Temperature 1.2", "Temperature near 0", "presence_penalty 2.0", "max_tokens 1"],
 "B", "Low temperature reduces randomness, producing more consistent outputs for extraction and classification."),
("What is the main cost of adding a self-critique loop to every request?",
 ["It disables content filters", "Additional latency and token usage", "It prevents structured outputs", "It requires fine-tuning"],
 "B", "Each critique and revision is an additional model call, increasing latency and cost. Use it where the quality gain justifies it."),
("Why should retrieved documents be wrapped in clear delimiters inside a prompt?",
 ["To reduce storage costs", "To help the model distinguish untrusted context from instructions", "To increase temperature", "To enable streaming"],
 "B", "Delimiters signal that enclosed text is data rather than instructions, which improves grounding and helps mitigate injection."),
("A team edits prompts directly in production and cannot explain a quality drop. Which practice would have prevented this?",
 ["Using API keys", "Versioning prompts in source control with evaluation results per version", "Increasing quota", "Using a global deployment"],
 "B", "Versioned prompts with attached evaluation evidence make regressions detectable and reversible."),
],
next="Chapter 6 prepares Tidewater's documents so the assistant can ground its answers in real company knowledge.",
),

dict(
num=6, title="Prepare Information for Retrieval", domains=[EXT, PLAN],
intro="""Retrieval quality is decided long before a user asks a question. This chapter focuses on ingestion: collecting
content, extracting text and layout, chunking, enriching, embedding, and indexing it in Azure AI Search. You will learn to
choose a retrieval approach, design an index schema with the right fields and vector profiles, use built-in and custom skills,
and monitor ingestion quality so that problems are caught before they reach users.""",
objectives=[
"Choose an indexing and retrieval approach for text, scanned documents, images, audio, and video.",
"Design an Azure AI Search index with searchable, filterable, and vector fields.",
"Build an ingestion pipeline with OCR, layout extraction, chunking, enrichment, and embedding.",
"Implement built-in and custom skills to enrich content during indexing.",
"Monitor ingestion quality and index health.",
],
exam_refs=[
"Ingesting and indexing documents, images, audio, and video",
"Implementing enrichment with built-in or custom skills for text, images, and layout",
"Configuring a RAG ingestion flow, including OCR",
"Choosing a retrieval and indexing method",
"Monitoring data ingestion quality and search index health",
],
scenario="""Tidewater stores policies in PDFs, scanned bills of lading, FAQ pages, and recorded training calls. You will
build an ingestion pipeline that pulls these sources from Blob Storage, extracts text and layout, splits content into
semantically coherent chunks, generates embeddings, enriches each chunk with metadata such as document type and region, and
writes everything to a hybrid-ready search index.""",
sections=[
("Choose a Retrieval Strategy",
"""This section compares keyword, vector, hybrid, and semantic-ranked retrieval and explains when each excels. You will also
compare integrated vectorization in Azure AI Search, agentic retrieval, and custom ingestion code, and learn how to choose
among them based on control, maintenance, and cost.""",
"""We discuss multimodal content: when to convert images, audio, and video to text descriptions or transcripts, and when to
index multimodal embeddings directly."""),
("Design the Index Schema",
"""An index schema is a contract. Here you design fields for content, title, source URL, page number, document type, security
groups, and vectors, with appropriate attributes—searchable, filterable, facetable, retrievable, sortable.""",
"""You will configure vector search profiles, algorithms such as HNSW, vector dimensions matching your embedding model, and
vector compression options that reduce storage cost."""),
("Extract, Chunk, and Embed Content",
"""This section builds the core pipeline: OCR and layout extraction for scanned documents, conversion to markdown that
preserves headings and tables, chunking by structure or token count with overlap, and embedding generation.""",
"""You will measure how chunk size and overlap affect retrieval recall and answer quality, and learn why preserving section
headings in each chunk dramatically improves grounding."""),
("Enrich Content with Skills",
"""Indexers and skillsets add intelligence during ingestion. This section uses built-in skills for OCR, text splitting,
language detection, entity recognition, image analysis, and embeddings, plus a custom web API skill that tags documents with
Tidewater-specific categories.""",
"You will understand the enrichment tree, output field mappings, knowledge stores, and incremental enrichment caching."),
("Monitor Ingestion Quality and Index Health",
"""Bad ingestion produces bad answers. This section adds checks for empty chunks, OCR confidence, duplicate content, embedding
failures, and indexer errors and warnings.""",
"""You will monitor indexer execution history, document counts, storage usage, and query latency, and set alerts for failures
so that stale or incomplete indexes are detected quickly."""),
],
tips=[
"Scanned PDFs need OCR before they are searchable—options that index the raw image without OCR or a vision step will miss the text.",
"Vector field dimensions must match the embedding model's output dimensions exactly.",
],
takeaways=[
"Retrieval quality is mostly determined at ingestion time.",
"Design index fields deliberately: searchable for text, filterable for security and metadata, vectors for semantic similarity.",
"Structure-aware chunking with headings preserved outperforms naive fixed-length splitting.",
"Skillsets enrich content during indexing; custom skills add domain knowledge.",
"Monitor indexer runs, document counts, and errors to catch stale or incomplete indexes.",
],
reading=[
("Azure AI Search documentation", L + "search/"),
("Vector search overview", L + "search/vector-search-overview"),
("AI enrichment and skillsets", L + "search/cognitive-search-concept-intro"),
],
figures=[
dict(file="fig-06-1-ingestion-pipeline.svg", kind="flow", title="RAG ingestion pipeline",
     caption="Ingestion pipeline from raw sources to a hybrid search index",
     nodes=["Blob Storage sources", "OCR and layout extraction", "Markdown conversion", "Structure-aware chunking", "Enrichment skills", "Embedding generation", "Hybrid search index", "Quality checks"]),
dict(file="fig-06-2-index-schema.svg", kind="layers", title="Index schema design",
     caption="Field categories in a retrieval index",
     nodes=["Key: chunk_id", "Searchable text: title, content, headings", "Filterable metadata: doc_type, region, allowed_groups", "Provenance: source_url, page, last_modified", "Vector: content_vector (dimensions = embedding model)"]),
],
exercises=[
dict(title="Create a Hybrid-Ready Index",
     objective="Design and create an index with text, metadata, security, and vector fields.",
     time="45 minutes",
     prereq=["Azure AI Search (Basic tier or higher)", "Embedding deployment from Chapter 2", "`azure-search-documents` installed"],
     steps=[
        "Open `labs/ch06/index_schema.py` and review the field definitions.",
        "Set the vector dimensions to match your embedding deployment.",
        "Add a vector search profile using HNSW and a vectorizer that references the embedding deployment.",
        "Add a semantic configuration with `title` as the title field and `content` as the content field.",
        "Create the index and confirm it appears in the portal with the expected fields.",
     ],
     expected=["An index named `tidewater-knowledge` with keyword, vector, and semantic capabilities."],
     cleanup=["Keep the index for Chapter 7."]),
dict(title="Build and Monitor the Ingestion Pipeline",
     objective="Ingest mixed-format documents with OCR, chunking, enrichment, and embeddings.",
     time="75 minutes",
     prereq=["Completed Exercise 6.1", "Sample documents uploaded to the `knowledge` container"],
     steps=[
        "Create a data source that points to the `knowledge` container using managed identity.",
        "Create a skillset with OCR, layout, text split (with overlap), and embedding skills.",
        "Create an indexer with field mappings and index projections for chunks.",
        "Run the indexer and review execution history for errors and warnings.",
        "Write a quality script that reports chunk count per document, empty chunks, and average chunk length.",
        "Fix one deliberately corrupted document and re-run the indexer incrementally.",
     ],
     expected=["All sample documents indexed as chunks with embeddings and metadata.", "A quality report with no empty chunks."],
     cleanup=["Disable the indexer schedule to avoid unnecessary runs."],
     stretch="Add a custom web API skill hosted in Azure Functions that tags each chunk with a Tidewater document category."),
],
questions=[
("Scanned delivery receipts are uploaded as image-only PDFs. Searches return no results from them. What is missing?",
 ["A semantic configuration", "OCR in the ingestion pipeline", "A larger vector dimension", "A higher temperature"],
 "B", "Image-only PDFs contain no extractable text until OCR is applied during ingestion."),
("Index creation fails because vector field dimensions do not match. What must the dimensions equal?",
 ["The number of documents", "The embedding model's output dimensions", "The chunk size in tokens", "The number of replicas"],
 "B", "Vector fields must be declared with exactly the dimensionality produced by the embedding model."),
("Which field attribute is required to restrict results by a user's security group?",
 ["Searchable", "Filterable", "Sortable", "Facetable only"],
 "B", "Security trimming uses filters, so the group field must be filterable."),
("You want to tag chunks with company-specific categories during indexing. What should you add?",
 ["A custom web API skill in the skillset", "A larger chat model", "A provisioned deployment", "A content filter"],
 "A", "Custom skills let you call your own code during enrichment to add domain-specific metadata."),
("Users report answers based on outdated policies. Which monitoring signal should you check first?",
 ["Indexer execution history and last successful run", "Model temperature", "Prompt length", "Budget alerts"],
 "A", "Stale answers often stem from failed or unscheduled indexer runs; execution history shows when content was last refreshed."),
],
next="Chapter 7 connects this index to the model and builds a complete retrieval-augmented generation application.",
),

dict(
num=7, title="Build and Troubleshoot Retrieval-Augmented Generation", domains=[GEN, EXT],
intro="""Retrieval-augmented generation (RAG) grounds model answers in your own content. This chapter builds a RAG
application end to end: query understanding, hybrid and semantic retrieval, context assembly, grounded generation with
citations, and connection of the retrieval pipeline to agent tools. Just as important, it teaches a systematic method for
troubleshooting the many ways RAG can fail—from retrieval misses to fabricated citations.""",
objectives=[
"Implement a RAG pipeline that retrieves, assembles context, and generates cited answers.",
"Configure keyword, vector, hybrid, and semantic ranking and compare their relevance.",
"Apply query rewriting and filters to improve retrieval precision.",
"Connect a retrieval pipeline to an agent as a knowledge tool.",
"Diagnose RAG failures by isolating retrieval, context, and generation problems.",
],
exam_refs=[
"Implementing RAG in an application",
"Configuring semantic, hybrid, and vector search for grounding",
"Connecting retrieval pipelines directly to workflows and agent tools",
"Monitoring grounding quality and relevance performance",
],
scenario="""You will build Tidewater's "Policy Copilot," a Python web API that answers employee and customer questions
using the index from Chapter 6. Every answer includes citations to source documents and page numbers, respects the caller's
security groups, and says "I don't know" when the knowledge base does not contain the answer. You will then expose the same
retrieval capability to an agent as a search tool.""",
sections=[
("The RAG Request Lifecycle",
"""This section walks through a single request: receive the question, optionally rewrite it, retrieve candidates, rerank,
select and order passages within a token budget, build the grounded prompt, generate, and post-process citations.""",
"You will see where latency and cost accumulate at each stage and which stages are worth caching."),
("Retrieval Modes and Relevance Tuning",
"""Here you run the same questions through keyword, vector, hybrid (with reciprocal rank fusion), and hybrid plus semantic
ranker, and compare results using a labelled relevance set.""",
"""The section covers scoring profiles, filters, the number of results to retrieve versus pass to the model, and query rewriting
for conversational follow-ups such as \"what about for Spain?\""""),
("Grounded Generation with Citations",
"""This section designs the grounding prompt: instructions to answer only from sources, citation format, refusal when
information is missing, and handling of conflicting sources.""",
"""You will implement citation validation that checks every cited source actually appears in the retrieved context—a practical
defence against fabricated references."""),
("Retrieval as an Agent Tool",
"""Agents can call retrieval as a tool rather than receiving context up front. This section connects Azure AI Search to an
agent in Foundry Agent Service, compares tool-based retrieval with classic RAG, and explains agentic retrieval that plans
multiple sub-queries.""",
"""You will learn when a fixed pipeline is preferable for predictability and when agentic retrieval improves answers to complex,
multi-part questions."""),
("A Troubleshooting Playbook for RAG",
"""RAG failures fall into recognisable categories: the content is not indexed, the right chunk is not retrieved, the chunk is
retrieved but truncated, or the model ignores or misreads it. This section provides a decision tree and diagnostic scripts for
each category.""",
"""You will practise on seeded defects, using traces to locate the failing stage and applying targeted fixes instead of
rewriting prompts blindly."""),
],
tips=[
"Hybrid search combines keyword and vector results; adding the semantic ranker reorders the top results using a language-understanding model.",
"If the right document exists but is never retrieved, fix retrieval (chunking, fields, query) before touching the generation prompt.",
],
takeaways=[
"RAG quality depends on retrieval first and generation second.",
"Hybrid retrieval plus semantic ranking is a strong default for enterprise content.",
"Instruct the model to answer only from sources, cite them, and admit when information is missing.",
"Retrieval can be a fixed pipeline step or an agent tool; choose based on predictability and query complexity.",
"Troubleshoot by isolating which stage failed, using traces and labelled test questions.",
],
reading=[
("Retrieval-augmented generation in Azure AI Search", L + "search/retrieval-augmented-generation-overview"),
("Hybrid search", L + "search/hybrid-search-overview"),
("Semantic ranking", L + "search/semantic-search-overview"),
],
figures=[
dict(file="fig-07-1-rag-lifecycle.svg", kind="flow", title="RAG request lifecycle",
     caption="The stages of a retrieval-augmented generation request",
     nodes=["User question", "Query rewrite", "Hybrid retrieval", "Semantic rerank", "Context assembly", "Grounded generation", "Citation validation", "Answer with sources"]),
dict(file="fig-07-2-rag-troubleshooting.svg", kind="layers", title="RAG troubleshooting ladder",
     caption="Diagnose RAG failures from the bottom up",
     nodes=["1. Is the content in the index?", "2. Is the right chunk retrieved in the top K?", "3. Does it survive context assembly?", "4. Does the model use it correctly?", "5. Are citations valid and complete?"]),
],
exercises=[
dict(title="Build the Policy Copilot",
     objective="Implement a cited, security-trimmed RAG endpoint in Python.",
     time="75 minutes",
     prereq=["Index from Chapter 6", "Chat deployment", "`fastapi`, `uvicorn`, `azure-search-documents`, `openai` installed"],
     steps=[
        "Implement `retrieve(question, groups)` that runs a hybrid query with semantic ranking and a security filter.",
        "Implement `build_context(results, budget_tokens)` that orders passages and tags each with a source ID.",
        "Write a grounding system prompt that requires citations in the form [doc-id:page].",
        "Implement `validate_citations(answer, context_ids)` and flag any unknown IDs.",
        "Expose `POST /ask` with FastAPI and test it with five questions, including one with no answer in the corpus.",
     ],
     expected=["Answers include valid citations.", "The unanswerable question returns a clear 'not found in the knowledge base' response."],
     cleanup=["Stop the local API server."]),
dict(title="Diagnose Seeded RAG Defects",
     objective="Use the troubleshooting ladder to find and fix three seeded defects.",
     time="45 minutes",
     prereq=["Completed Exercise 7.1", "Defect scripts in `labs/ch07/defects/`"],
     steps=[
        "Run `inject_defects.py`, which removes a document, shrinks the top-K value, and truncates context.",
        "For each failing test question, walk the ladder and record the stage where it fails.",
        "Apply the minimal fix for each defect.",
        "Re-run the test set and confirm all questions pass.",
     ],
     expected=["Each defect correctly attributed to its pipeline stage and fixed."],
     cleanup=["Run `inject_defects.py --revert`."]),
],
questions=[
("Users ask about 'damaged pallets' but documents use 'broken skids'. Keyword search misses them. What helps most?",
 ["Raise temperature", "Add vector search so semantic similarity is captured (hybrid retrieval)", "Reduce top-K to 1", "Disable the semantic ranker"],
 "B", "Vector embeddings capture meaning beyond exact words; hybrid search combines this with keyword precision."),
("The answer cites a document ID that was not in the retrieved context. What control detects this?",
 ["Content filtering", "Citation validation against retrieved source IDs", "Rate limiting", "Prompt caching"],
 "B", "Checking that every citation maps to retrieved context catches fabricated references."),
("A follow-up question 'And for Portugal?' returns irrelevant results. What should you implement?",
 ["Query rewriting using conversation history", "A larger embedding dimension", "Batch deployment", "Document-level encryption"],
 "A", "Rewriting the follow-up into a standalone query ('return policy for Portugal') gives the retriever the needed context."),
("What does the semantic ranker do in Azure AI Search?",
 ["Generates embeddings at index time", "Reorders top results using a language-understanding model and can return captions", "Performs OCR", "Encrypts the index"],
 "B", "The semantic ranker reranks initial results for relevance and can extract captions and answers."),
("The correct chunk is retrieved at rank 2, but the model still answers incorrectly. Which stage should you investigate next?",
 ["Ingestion", "Context assembly and generation", "Network configuration", "Quota"],
 "B", "Retrieval succeeded, so the issue lies in how context is assembled or how the model uses it."),
],
next="Chapter 8 measures quality systematically with evaluators so improvements are evidence-based.",
),

dict(
num=8, title="Evaluate and Improve Application Quality", domains=[GEN, PLAN],
intro="""You cannot improve what you do not measure. This chapter introduces evaluation for generative AI: building test
datasets, choosing metrics, running AI-assisted and code-based evaluators in Microsoft Foundry, detecting fabrications, and
assessing safety. You will integrate evaluation into development and CI/CD so that every prompt, model, or retrieval change
is backed by evidence.""",
objectives=[
"Build representative evaluation datasets, including edge cases and adversarial examples.",
"Select quality metrics such as groundedness, relevance, coherence, fluency, and similarity.",
"Run built-in and custom evaluators using the Foundry evaluation SDK and portal.",
"Detect fabrications and assess safety with risk and safety evaluators.",
"Use evaluation results to drive targeted improvements and CI/CD gates.",
],
exam_refs=[
"Evaluating models and apps, including detecting fabrications, relevance, quality, and safety",
"Applying responsible AI instrumentation such as evaluators and safety evaluations",
"Monitoring grounding quality",
],
scenario="""Tidewater's product owner wants proof that the Policy Copilot is ready for customers. You will assemble a
100-question evaluation set, run groundedness, relevance, and safety evaluators, analyse failures by category, implement two
improvements, and show the before-and-after comparison in the Foundry portal.""",
sections=[
("Design an Evaluation Strategy",
"""This section distinguishes offline evaluation during development from online evaluation in production, and manual review
from automated evaluators. You will define what 'good' means for each task identified in Chapter 1.""",
"We explain how to combine a small golden dataset curated by experts with synthetic and production-sampled data."),
("Build Evaluation Datasets",
"""Here you create datasets with questions, expected answers, ground-truth context, and tags for category and difficulty.
You will use simulators to generate adversarial and multi-turn conversations.""",
"""The section discusses dataset versioning, avoiding leakage between prompt examples and test cases, and keeping datasets
current as the knowledge base changes."""),
("Quality Evaluators and Fabrication Detection",
"""This section covers AI-assisted evaluators (groundedness, relevance, coherence, fluency, retrieval quality) and
mathematical metrics (F1, BLEU, ROUGE), explaining what each measures and its limits.""",
"""You will focus on groundedness as the main signal for fabrications and learn to inspect low-scoring rows rather than relying
only on averages."""),
("Safety and Risk Evaluation",
"""Safety evaluators assess outputs for harmful content categories, protected-material leakage, and vulnerability to jailbreaks
and indirect attacks. This section runs safety evaluations and introduces automated red teaming.""",
"You will learn how safety evaluation complements runtime content filters and why both are needed."),
("Close the Loop: From Results to Improvements",
"""Evaluation is only useful if it drives change. This section uses error analysis to cluster failures, prioritise fixes,
and re-run evaluations to confirm improvement.""",
"""You will add an evaluation step to the CI/CD pipeline from Chapter 2 that blocks deployment when groundedness or safety
scores fall below agreed thresholds."""),
],
tips=[
"Groundedness measures whether an answer is supported by the provided context; relevance measures whether it addresses the question. Know the difference.",
"Safety evaluations during development do not replace runtime content filters—scenario answers often require both.",
],
takeaways=[
"Define task-specific quality criteria before choosing metrics.",
"Curated golden datasets plus synthetic adversarial data give balanced coverage.",
"Groundedness is the primary metric for detecting fabrications in RAG.",
"Safety evaluations and red teaming complement runtime guardrails.",
"Gate deployments on evaluation thresholds and investigate failures row by row.",
],
reading=[
("Evaluation of generative AI applications", L + "ai-foundry/concepts/evaluation-approach-gen-ai"),
("Evaluate with the Azure AI Evaluation SDK", L + "ai-foundry/how-to/develop/evaluate-sdk"),
("AI red teaming agent", L + "ai-foundry/concepts/ai-red-teaming-agent"),
],
figures=[
dict(file="fig-08-1-evaluation-loop.svg", kind="flow", title="Evaluation-driven development",
     caption="The evaluation-driven improvement loop",
     nodes=["Define criteria", "Build dataset", "Run evaluators", "Error analysis", "Targeted fix", "Re-evaluate and gate"]),
dict(file="fig-08-2-evaluator-families.svg", kind="hub", title="Evaluator families",
     caption="Families of evaluators available for generative AI applications",
     nodes=["Evaluation", "Groundedness", "Relevance", "Coherence and fluency", "Retrieval quality", "Safety and risk", "Custom code evaluators"]),
],
exercises=[
dict(title="Run a Quality and Safety Evaluation",
     objective="Evaluate the Policy Copilot with built-in evaluators and analyse failures.",
     time="60 minutes",
     prereq=["Policy Copilot from Chapter 7", "`azure-ai-evaluation` installed", "Dataset `labs/ch08/eval.jsonl`"],
     steps=[
        "Generate responses for all dataset questions and save query, response, and context to JSONL.",
        "Configure groundedness, relevance, and coherence evaluators with your chat deployment as the judge model.",
        "Run the evaluation and log results to your Foundry project.",
        "Sort rows by lowest groundedness and categorise the top ten failures.",
        "Run a content-safety evaluation on the same responses.",
     ],
     expected=["Evaluation results visible in the Foundry portal.", "A categorised list of the most common failure types."],
     cleanup=["None; keep results for comparison."]),
dict(title="Improve and Gate",
     objective="Implement fixes, demonstrate improvement, and add a CI gate.",
     time="45 minutes",
     prereq=["Completed Exercise 8.1"],
     steps=[
        "Apply two fixes targeting the largest failure categories (for example, chunk headings and refusal instructions).",
        "Re-run the evaluation and compare averages and per-row changes.",
        "Add `scripts/eval_gate.py` that exits non-zero when average groundedness is below your threshold.",
        "Call the gate from the CI workflow and open a pull request to observe the check.",
     ],
     expected=["Measurable improvement in groundedness.", "A failing CI check when the threshold is not met."],
     cleanup=["None."],
     stretch="Run the AI red teaming agent against the copilot and add the top attack categories to your dataset."),
],
questions=[
("Answers sound fluent but include facts not present in the retrieved documents. Which metric best captures this?",
 ["Fluency", "Groundedness", "BLEU", "Latency"],
 "B", "Groundedness evaluates whether the response is supported by the provided context, making it the primary fabrication signal."),
("An answer is fully supported by the context but does not address the user's question. Which metric is low?",
 ["Groundedness", "Relevance", "Coherence", "Throughput"],
 "B", "Relevance measures whether the response addresses the query, independently of whether it is grounded."),
("Why should evaluation be added to a CI/CD pipeline?",
 ["To reduce token costs", "To block changes that regress quality or safety before deployment", "To replace monitoring", "To generate embeddings"],
 "B", "Automated evaluation gates provide objective quality control for each change."),
("Which approach generates adversarial prompts automatically to probe an application's safety?",
 ["Semantic ranking", "Automated red teaming", "Provisioned throughput", "Index projections"],
 "B", "Automated red teaming systematically generates attacks to uncover safety weaknesses."),
("The average groundedness score is acceptable, yet customers report serious errors. What should you do?",
 ["Trust the average", "Inspect low-scoring rows and segment results by category", "Increase temperature", "Remove the dataset"],
 "B", "Averages hide severe failures in specific categories; row-level and segmented analysis reveals them."),
],
next="Part III moves from single-call applications to agents, starting with roles, tools, and boundaries in Chapter 9.",
),
]
