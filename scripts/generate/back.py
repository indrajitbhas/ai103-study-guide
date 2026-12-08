"""Writes back matter: appendices A-G, bibliography, index, colophon."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from render import write, LAST_UPDATED, SKILLS_BASELINE  # noqa: E402

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
BM = os.path.join(ROOT, "back-matter")
TOC = json.load(open(os.path.join(os.path.dirname(__file__), "toc.json")))
L = "https://learn.microsoft.com/azure/"
F = {}

# --------------------------------------------------------------- Appendix A
COVERAGE = [
("Plan and manage an Azure AI solution (25–30%)", [
  ("Choose Foundry services for generative AI and agents", "Model selection (LLM, SLM, multimodal, Foundry Tools); service choice for generation, grounding, vector search, agents, multimodal; retrieval and indexing method; memory, tool, and knowledge integration", "1, 6, 9, 11"),
  ("Set up AI solutions in Foundry", "Infrastructure design; deployment options; model and agent deployment configuration; CI/CD integration", "1, 2, 4, 19"),
  ("Manage, monitor, and secure AI systems", "Quotas, scaling, rate limits, cost; model performance, drift, safety, grounding monitoring; ingestion quality and index health; managed identity, private networking, keyless access, roles", "1, 3, 4, 6, 8, 12"),
  ("Implement responsible AI across generative and agentic systems", "Safety filters, guardrails, moderation; evaluators and safety evaluations; trace logging, provenance, approvals; oversight modes and tool-access controls", "1, 8, 10, 12, 18"),
]),
("Implement generative AI and agentic solutions (30–35%)", [
  ("Build generative applications by using Foundry", "Deploy and consume LLMs, small, code, and multimodal models; RAG; workflows and multistep pipelines; evaluation including fabrication detection; SDK and connector integration; connecting apps to projects", "2, 5, 7, 8"),
  ("Build agents by using Foundry", "Roles, goals, conversation tracking, tool schemas; retrieval, function calling, memory; tool integration (APIs, knowledge, search, Content Understanding, functions); multi-agent orchestration; safeguarded autonomy and approvals; monitoring and error analysis", "9, 10, 11, 12"),
  ("Optimize and operationalize generative AI systems", "Prompt engineering and parameters; reflection and self-critique; tracing, token analytics, safety signals, latency; multi-model and hybrid LLM–rules orchestration", "5, 11, 12"),
]),
("Implement computer vision solutions (10–15%)", [
  ("Image- and video-generation solutions", "Text- and reference-based image and video generation; inpainting and mask-based edits; video editing; generation controls", "14"),
  ("Multimodal understanding workflows", "Visual analysis; captions; visual question answering; alt text and extended descriptions; Content Understanding visual extraction; video analysis; single-task and pro-mode pipelines; object and region identification", "13"),
  ("Responsible AI for multimodal content", "Unsafe visual content filters; injection via embedded text; watermarks, prohibited symbols, brand rules", "14, 18"),
]),
("Implement text analysis solutions (10–15%)", [
  ("Language model text analysis", "Entities, topics, summaries, structured JSON; sentiment, tone, safety, sensitive content; Translator and LLM translation; domain customisation", "5, 15"),
  ("Speech solutions", "Speech-to-text and text-to-speech for agents; speech as an agent modality and custom speech; audio reasoning; speech translation", "16"),
]),
("Implement information extraction solutions (10–15%)", [
  ("Retrieval and grounding pipelines", "Ingest and index documents, images, audio, video; semantic, hybrid, vector search; enrichment skills; RAG ingestion with OCR; connecting retrieval to workflows and agent tools", "6, 7"),
  ("Extract content from documents", "Multimodal OCR, layout, and field extraction; clean grounded representations with Content Understanding; analyzers producing structured or markdown output", "17"),
]),
]


def appendix_a():
    out = ["# Appendix A: Exam-Objective Coverage Map", "",
           f"> **Last updated:** {LAST_UPDATED} · **Skills baseline:** AI-103 skills measured as of {SKILLS_BASELINE}.", "",
           "This map links each skill area in the published AI-103 study guide to the chapters, exercises, and review questions that "
           "cover it. Objective descriptions are paraphrased summaries; the authoritative wording is in the official study guide at "
           "https://learn.microsoft.com/credentials/certifications/resources/study-guides/ai-103. When Microsoft updates the "
           "outline, this appendix is revised first and the change is recorded in the CHANGELOG.", "",
           "Chapters 19–22 (capstone, scenario reasoning, practice assessment, final review) span all domains and are not repeated in "
           "every row.", ""]
    for dom, rows in COVERAGE:
        out += [f"## {dom}", "", "| Skill group | What is covered (paraphrased) | Chapters |", "|---|---|---|"]
        out += [f"| {a} | {b} | {c} |" for a, b, c in rows]
        out.append("")
    out += ["## Chapter-to-Domain Index", "", "| Chapter | Title | Domain(s) | Exercises | Review questions |", "|---|---|---|---|---|"]
    for p in TOC["parts"]:
        for c in p["chapters"]:
            doms = "; ".join(d.split(" (")[0] for d in c["domains"])
            out.append(f"| {c['num']} | {c['title']} | {doms} | {'Yes' if c['has_ex'] else '—'} | {'Yes' if c['has_rq'] else '—'} |")
    out += ["", "## Self-Assessment Tracker", "",
            "Rate your confidence for each skill group from 1 (unfamiliar) to 5 (could teach it). Revisit any group below 4 before your exam.", "",
            "| Skill group | Confidence (1–5) | Date | Notes |", "|---|---|---|---|"]
    for _, rows in COVERAGE:
        out += [f"| {a} |  |  |  |" for a, _, _ in rows]
    return "\n".join(out) + "\n"


F["appendix-a-exam-coverage.md"] = appendix_a()

F["appendix-b-prerequisites.md"] = f"""# Appendix B: Python and Azure Prerequisites

> **Last updated:** {LAST_UPDATED}

The AI-103 audience profile expects experience developing applications in Python and familiarity with AI, generative AI, and
Azure services. This appendix lists what you should know before Chapter 1 and how to fill gaps quickly.

## B.1 Python Skills Checklist

You should be comfortable with the following. Each item is used in the labs.

- Creating and activating virtual environments (`python -m venv`) and installing packages with `pip` and `requirements.txt`.
- Functions, classes, type hints, `dataclasses`, and `enum`.
- Reading environment variables (`os.environ`) and using `.env` files with `python-dotenv`.
- Working with JSON (`json`), files and paths (`pathlib`), and JSON Lines datasets.
- Exception handling and simple retry logic.
- Asynchronous basics (`async`/`await`) for streaming and real-time audio examples.
- Data validation with `pydantic` models.
- Simple web APIs with `fastapi` and `uvicorn`.
- Running tests with `pytest`.

## B.2 Azure Concepts Checklist

- Microsoft Entra ID tenants, users, groups, service principals, and managed identities.
- Subscriptions, resource groups, regions, and resource providers.
- Azure role-based access control (RBAC): role definitions, assignments, scopes; control plane vs. data plane.
- Virtual networks, private endpoints, and private DNS zones at a conceptual level.
- Azure Storage accounts and blob containers.
- Azure Monitor, Log Analytics, and Application Insights basics.
- Cost Management budgets and alerts.

## B.3 Accounts and Subscriptions

1. An Azure subscription where you can create resources and role assignments. A free or pay-as-you-go subscription works for
   most labs; some models or features require specific regions or approval.
2. A GitHub account for the companion repository and the CI/CD exercises.
3. A Microsoft Learn profile for the official practice assessment and exam scheduling.

> **Cost warning:** Labs create billable resources. Set a budget alert (Chapter 4) before you start and delete resources after
> each session (Appendix C).

## B.4 Workstation Setup

| Tool | Purpose | Install check |
|---|---|---|
| Python 3.11+ | Lab code | `python --version` |
| Azure CLI | Resource management and sign-in | `az version` |
| Azure Developer CLI (`azd`) | Environment provisioning | `azd version` |
| Git | Source control | `git --version` |
| Visual Studio Code | Editor, with Python and Bicep extensions | — |
| Docker (optional) | Containerised deployment labs | `docker --version` |

## B.5 Core Python Packages

Install per chapter from `labs/chNN/requirements.txt`. The packages used across the book include:

`azure-identity`, `azure-ai-projects`, `azure-ai-agents`, `azure-ai-evaluation`, `azure-search-documents`,
`azure-ai-contentsafety`, `azure-ai-textanalytics`, `azure-ai-documentintelligence`, `azure-cognitiveservices-speech`,
`azure-monitor-opentelemetry`, `openai`, `pydantic`, `python-dotenv`, `tiktoken`, `tenacity`, `fastapi`, `uvicorn`, `pytest`.

Exact versions verified for this edition are listed in Appendix G.

## B.6 Recommended Warm-Up Learning

- Microsoft Learn: *Get started with AI on Azure* and *Develop generative AI apps in Azure* learning paths.
- Python documentation tutorial sections on modules, virtual environments, and `asyncio`.
- Azure fundamentals material on identity, governance, and networking.
"""

F["appendix-c-lab-operations.md"] = f"""# Appendix C: Lab Setup, Troubleshooting, and Cleanup

> **Last updated:** {LAST_UPDATED}

## C.1 Standard Lab Environment

All labs assume the following conventions:

- **Resource groups:** `rg-tidewater-dev` (Chapters 2–18) and `rg-tidewater-capstone` (Chapter 19).
- **Tags:** `project=ai103-book`, `env=<dev|capstone>`, `owner=<your-alias>`.
- **Authentication:** Microsoft Entra ID via `DefaultAzureCredential`; local (key) authentication disabled from Chapter 3.
- **Configuration:** a `.env` file per lab folder (never committed) containing endpoints and deployment names.

Example `.env` (values are illustrative):

```bash
AZURE_AI_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_API_VERSION="<api-version-from-appendix-g>"
CHAT_DEPLOYMENT="chat"
EMBEDDING_DEPLOYMENT="embedding"
AZURE_SEARCH_ENDPOINT="https://<search>.search.windows.net"
AZURE_SEARCH_INDEX="tidewater-knowledge"
```

## C.2 Setup Checklist

1. Sign in: `az login` and `az account set --subscription <id>`.
2. Confirm the region supports the models and features you need (check the model availability pages listed in Appendix E).
3. Create the resource group with tags.
4. Deploy the Chapter 2 infrastructure template.
5. Assign yourself the required data-plane roles (Chapter 3).
6. Create and activate a Python virtual environment; install the chapter's requirements.
7. Create a budget alert for the resource group.

## C.3 Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| `401 Unauthorized` / `403 Forbidden` | Missing data-plane role, wrong tenant, or role not yet propagated | Assign the correct role at the right scope; wait a few minutes; run `az account show` to confirm the tenant |
| `DefaultAzureCredential failed to retrieve a token` | Not signed in, or credential chain picks the wrong identity | Run `az login`; set `AZURE_CLIENT_ID` for user-assigned identities; use an explicit credential |
| `404 DeploymentNotFound` | Deployment name mismatch or wrong endpoint | Check the deployment name in the portal and your `.env` |
| `429 Too Many Requests` | Rate limit exceeded | Retry with backoff; increase TPM allocation; reduce prompt size (Chapter 4) |
| Content filtered response | Input or output triggered a safety policy | Inspect filter results; adjust inputs; review policy (Chapter 18) |
| Search returns no results | Indexer failed, wrong index name, or missing OCR | Check indexer execution history and index document count (Chapter 6) |
| Vector dimension error | Embedding model dimension does not match field | Align field dimensions with the embedding model |
| Private endpoint DNS failure | Missing private DNS zone link | Link the private DNS zone to the virtual network (Chapter 3) |
| Model not available in region | Regional availability | Choose another region or deployment type |

## C.4 Cost Control

- Delete resources at the end of every session unless the next chapter needs them.
- Use the smallest viable tiers (for example, Basic for Azure AI Search) in labs.
- Disable indexer schedules and continuous evaluations when not in use.
- Prefer standard (pay-per-token) deployments for labs; never purchase provisioned throughput for practice.
- Review Cost Management daily while running labs.

## C.5 Cleanup

```bash
# Delete everything created for the book
az group delete --name rg-tidewater-dev --yes --no-wait
az group delete --name rg-tidewater-capstone --yes --no-wait

# Purge soft-deleted Foundry / Cognitive Services resources if you need to reuse names
az cognitiveservices account list-deleted -o table
az cognitiveservices account purge --name <name> --resource-group <rg> --location <region>
```

After deletion, confirm in Cost Management that no charges continue to accrue, and remove role assignments and app
registrations created for CI/CD.
"""

GLOSSARY = [
("Agent", "A software component in which a model decides which actions or tools to use, in a loop, to achieve a goal.", "9"),
("Agentic retrieval", "A retrieval approach in which a model plans and executes multiple sub-queries against a search index to answer complex questions.", "7"),
("Alt text", "A short textual alternative for an image that conveys its purpose to people using assistive technology.", "13"),
("Analyzer", "In Content Understanding, a configured definition of what to extract or generate from a type of content.", "13, 17"),
("Approval workflow", "A process that pauses an automated action until a person approves or rejects it.", "10"),
("Architecture decision record (ADR)", "A short, dated document capturing a design decision, its context, options considered, and consequences.", "1"),
("Batch deployment", "A deployment type that processes large asynchronous workloads at lower cost without real-time latency guarantees.", "4"),
("Chunking", "Splitting documents into smaller passages for embedding and retrieval.", "6"),
("Citation validation", "Checking that sources cited in a generated answer were actually present in the retrieved context.", "7"),
("Content filter", "A runtime safety system that detects and acts on harmful content categories in model inputs and outputs.", "18"),
("Content Understanding", "A Foundry Tool that analyzes documents, images, audio, and video to produce structured fields and markdown.", "13, 17"),
("Control plane", "Operations that create, configure, or delete Azure resources.", "3"),
("Data plane", "Operations that use a resource's data or functionality, such as calling a model or querying an index.", "3"),
("Data zone deployment", "A deployment type that processes data within a defined geographic zone while pooling capacity across regions in that zone.", "2"),
("DefaultAzureCredential", "An Azure Identity class that tries a chain of credential sources to authenticate without hard-coded secrets.", "2, 3"),
("Diarisation", "Identifying and labelling different speakers in an audio transcript.", "16"),
("Embedding", "A numeric vector representing the meaning of text, images, or other content, used for similarity search.", "6"),
("Evaluator", "A function or model that scores application outputs on a quality or safety dimension.", "8"),
("Few-shot prompting", "Including a small number of examples in a prompt to demonstrate the desired output.", "5"),
("Foundry project", "A workspace within a Foundry resource that holds agents, evaluations, files, and connections for a team or application.", "2"),
("Foundry resource", "The top-level Azure resource for Microsoft Foundry, holding networking, quotas, and model deployments shared by projects.", "2"),
("Foundry Tools", "Prebuilt AI capabilities in Microsoft Foundry such as Language, Translator, Speech, Vision, Document Intelligence, and Content Understanding.", "1"),
("Function calling", "A model capability to return structured arguments for a developer-defined function rather than plain text.", "9"),
("Groundedness", "The degree to which a response is supported by the provided source context.", "8"),
("Handoff", "An orchestration pattern in which one agent transfers control of an interaction to another agent.", "11"),
("Hybrid search", "Retrieval that combines keyword and vector search results, typically merged with reciprocal rank fusion.", "7"),
("Idempotency key", "A unique value that allows an operation to be retried safely without producing duplicate effects.", "10"),
("Indexer", "An Azure AI Search component that pulls content from a data source, optionally enriches it, and writes it to an index.", "6"),
("Indirect prompt injection", "Malicious instructions embedded in content the model processes, such as documents, emails, or images.", "3, 14"),
("Inpainting", "Editing a selected region of an image, defined by a mask, according to a prompt.", "14"),
("Managed identity", "An Entra ID identity automatically managed by Azure for a resource, used for keyless authentication.", "3"),
("Model router", "A component that selects which model handles a request based on complexity, cost, or other criteria.", "11"),
("Multimodal model", "A model that accepts or produces more than one modality, such as text, images, and audio.", "13"),
("Observability", "The ability to understand system behaviour from traces, metrics, and logs.", "12"),
("OCR", "Optical character recognition: converting text in images or scans into machine-readable text.", "6, 17"),
("Oversight mode", "The degree of human involvement required for an agent action, from autonomous to human-led.", "10"),
("Private endpoint", "A network interface that connects privately to an Azure service over a virtual network.", "3"),
("Prompt shields", "A safety capability that detects jailbreak attempts and indirect prompt attacks.", "18"),
("Provenance", "Metadata describing the origin of an output, such as sources, model version, and prompt version.", "10, 18"),
("Provisioned throughput", "Reserved model processing capacity purchased in units for predictable performance.", "4"),
("Quota", "The maximum capacity, typically tokens per minute, available to a subscription for a model in a region.", "4"),
("RAG (retrieval-augmented generation)", "A pattern that retrieves relevant content and supplies it to a model to ground its response.", "7"),
("Red teaming", "Systematically probing a system with adversarial inputs to discover safety weaknesses.", "8"),
("Reflection", "A technique in which a model critiques and revises its own output against explicit criteria.", "5"),
("Semantic ranker", "An Azure AI Search capability that reorders top results using language understanding.", "7"),
("Skillset", "A set of enrichment steps applied by an indexer during ingestion.", "6"),
("Small language model (SLM)", "A compact language model that trades breadth of capability for lower cost and latency.", "1"),
("SSML", "Speech Synthesis Markup Language, used to control pronunciation, pauses, and style in text-to-speech.", "16"),
("Structured outputs", "A model feature that constrains responses to a supplied JSON schema.", "5"),
("Tokens per minute (TPM)", "The rate-limit unit for model deployments, counting prompt and completion tokens.", "4"),
("Tool schema", "The name, description, and JSON parameter schema that describe a tool to a model.", "9"),
("Trace", "A record of the spans that make up a single request or agent run.", "12"),
("Vector search", "Retrieval based on similarity between embedding vectors.", "6, 7"),
("Word error rate (WER)", "A speech recognition metric based on substitutions, deletions, and insertions relative to a reference.", "16"),
]


def glossary():
    out = ["# Appendix D: Glossary", "", f"> **Last updated:** {LAST_UPDATED} · Definitions are written independently by the author for this book.", ""]
    letter = ""
    for term, defn, ch in sorted(GLOSSARY, key=lambda g: g[0].lower()):
        if term[0].upper() != letter:
            letter = term[0].upper()
            out += [f"## {letter}", ""]
        out += [f"**{term}** — {defn} *(Chapter {ch})*", ""]
    return "\n".join(out)


F["appendix-d-glossary.md"] = glossary()

F["appendix-e-resources.md"] = f"""# Appendix E: Official Resources (Annotated)

> **Last updated:** {LAST_UPDATED} · Links verified on the date above; Microsoft occasionally reorganises documentation URLs.

## Exam and Certification

- **AI-103 study guide** — https://learn.microsoft.com/credentials/certifications/resources/study-guides/ai-103
  The authoritative skills outline and weights. Check it before you book and again a week before your exam.
- **Exam sandbox** — https://aka.ms/examdemo
  Lets you try the exam interface and question types without pressure.
- **Exam scoring and score reports** — https://learn.microsoft.com/credentials/certifications/exam-scoring-reports
  Explains scaled scoring and the passing score of 700.
- **Certification renewal** — https://learn.microsoft.com/credentials/certifications/renew-your-microsoft-certification
  Associate certifications are renewed annually through a free online assessment.

## Platform Documentation

- **Microsoft Foundry** — {L}ai-foundry/ — Resources, projects, deployments, agents, evaluation, tracing.
- **Foundry Agent Service** — {L}ai-foundry/agents/overview — Agent concepts, tools, connected agents, and workflows.
- **Azure OpenAI in Foundry Models** — {L}ai-foundry/openai/ — Chat, reasoning, structured outputs, function calling, image and video generation, realtime audio.
- **Azure AI Search** — {L}search/ — Indexes, indexers, skillsets, vector, hybrid, and semantic search, agentic retrieval.
- **Azure AI Content Safety** — {L}ai-services/content-safety/ — Text and image moderation, prompt shields, groundedness and protected-material detection.
- **Content Understanding** — {L}ai-services/content-understanding/ — Analyzers for documents, images, audio, and video.
- **Document Intelligence** — {L}ai-services/document-intelligence/ — Layout, prebuilt, and custom document models.
- **Azure AI Language** — {L}ai-services/language-service/ — NER, PII, sentiment, summarisation, custom models.
- **Azure Translator** — {L}ai-services/translator/ — Text and document translation, custom glossaries.
- **Azure AI Speech** — {L}ai-services/speech-service/ — Speech-to-text, text-to-speech, custom speech, speech translation.

## Architecture and Operations

- **Azure Well-Architected Framework: AI workloads** — {L}well-architected/ai/ — Design principles for reliable, secure, cost-effective AI.
- **Azure Architecture Center** — {L}architecture/ — Reference architectures including baseline Foundry chat.
- **Azure Monitor OpenTelemetry** — {L}azure-monitor/app/opentelemetry-overview — Tracing and telemetry for Python apps.
- **Azure Cost Management** — {L}cost-management-billing/ — Budgets, alerts, and cost analysis.

## SDKs and Samples

- **Azure SDK for Python** — https://learn.microsoft.com/python/api/overview/azure/ — Reference for all client libraries used in the labs.
- **Azure Samples on GitHub** — https://github.com/Azure-Samples — Official sample applications for RAG, agents, and multimodal scenarios.

## Responsible AI

- **Microsoft Responsible AI** — https://www.microsoft.com/ai/responsible-ai — Principles and standards.
- **Responsible AI for Microsoft Foundry** — {L}ai-foundry/responsible-use-of-ai-overview — Transparency notes and practices.

## Community

- **Microsoft Q&A** — https://learn.microsoft.com/answers/ — Ask product questions.
- **Microsoft Tech Community: AI** — https://techcommunity.microsoft.com/ — Product announcements and discussions.
"""

F["appendix-f-rights.md"] = f"""# Appendix F: Rights and Attribution Register

> **Last updated:** {LAST_UPDATED}

This register records the origin and rights status of every non-trivial element of the book so that the manuscript can be
published, translated, or updated without rights uncertainty. Update it whenever new third-party material is added.

| ID | Element | Source / creator | Rights basis | Status |
|---|---|---|---|---|
| F-01 | Manuscript text | Indrajit Bhaskaran | Original work, © 2026 the author | Cleared |
| F-02 | All chapter diagrams (`part-*/chapter-*/images/*.svg`) | Author, generated with Python scripts in this repository | Original work | Cleared |
| F-03 | Part opener graphics (`assets/images/parts/`) | Author | Original work | Cleared |
| F-04 | Cover artwork (`assets/images/cover/`) | Author | Original work; no stock imagery or third-party logos | Cleared |
| F-05 | Review and practice questions | Author | Original; not derived from any exam content | Cleared |
| F-06 | Lab source code | Author | MIT License (see `LICENSE.md`) | Cleared |
| F-07 | Exam skills outline references | Microsoft Learn AI-103 study guide | Paraphrased summaries with link to source; no verbatim reproduction of the full outline | Cleared (paraphrase) |
| F-08 | Epigraph: Alan Kay quotation | Alan Kay (1971) | Short quotation, fair use / fair dealing | Cleared (short quote) |
| F-09 | Epigraph: Arthur C. Clarke quotation | *Profiles of the Future* | Short quotation, fair use / fair dealing | Cleared (short quote) |
| F-10 | Trademarks (Microsoft, Azure, Foundry, etc.) | Microsoft | Nominative/editorial use with trademark notice on copyright page | Cleared |
| F-11 | Tidewater Logistics case study | Author | Fictional; no real organisation depicted | Cleared |
| F-12 | Portal screenshots (future) | Author captures of Microsoft portals | Permitted under Microsoft's screenshot use guidelines with attribution | Pending — record capture date per image |
| F-13 | Foreword | To be confirmed | Written permission required from foreword author | Pending |
| F-14 | Author photo | To be supplied by author | Author-owned or licensed photo | Pending |

## Attribution Practices

- Screenshots must show only lab data and must not include personal or customer information.
- Any third-party diagram or sample adapted in future editions must be listed here with its licence and attribution text.
- Fonts used in print and eBook editions must permit embedding (see the Colophon).
"""

F["appendix-g-versions.md"] = f"""# Appendix G: Tested Versions and Verification Dates

> **Last updated:** {LAST_UPDATED}

Cloud services and SDKs change frequently. This appendix records the baseline used for each edition. Before publication of any
edition, every lab is re-run against this baseline and the **Verified on** column is updated. Rows marked *Pending* have not yet
been verified for this manuscript version.

## G.1 Exam Baseline

| Item | Value |
|---|---|
| Exam | AI-103: Developing AI Apps and Agents on Azure |
| Skills outline version | Skills measured as of {SKILLS_BASELINE} |
| Study guide page last checked | {LAST_UPDATED} (page showed "Last updated on 10/31/2026") |
| Book manuscript version | 1.0.0-draft |

## G.2 Language and Tools

| Component | Baseline | Verified on |
|---|---|---|
| Python | 3.11 / 3.12 | Pending |
| Azure CLI | Latest 2.x at time of verification | Pending |
| Azure Developer CLI | Latest 1.x at time of verification | Pending |
| Bicep | Latest at time of verification | Pending |

## G.3 Python Packages

| Package | Baseline version | Used in chapters | Verified on |
|---|---|---|---|
| azure-identity | Latest stable | All | Pending |
| azure-ai-projects | Latest stable | 2, 8, 9–12, 19 | Pending |
| azure-ai-agents | Latest stable | 9–12 | Pending |
| azure-ai-evaluation | Latest stable | 8, 12, 18 | Pending |
| openai | Latest 1.x/2.x stable | 2, 4, 5, 7, 13–16 | Pending |
| azure-search-documents | Latest stable | 3, 6, 7 | Pending |
| azure-ai-contentsafety | Latest stable | 14, 18 | Pending |
| azure-ai-textanalytics | Latest stable | 15 | Pending |
| azure-ai-documentintelligence | Latest stable | 17 | Pending |
| azure-cognitiveservices-speech | Latest stable | 16 | Pending |
| azure-monitor-opentelemetry | Latest stable | 12 | Pending |
| pydantic | 2.x | 5, 9, 10 | Pending |
| tiktoken, tenacity, fastapi, uvicorn, pytest | Latest stable | Various | Pending |

## G.4 Services and API Versions

| Service | API version / model | Region tested | Verified on |
|---|---|---|---|
| Microsoft Foundry project endpoint | Record version used | Record region | Pending |
| Chat model deployment | Record model and version | Record region | Pending |
| Embedding model deployment | Record model and dimensions | Record region | Pending |
| Azure AI Search | Record REST API version | Record region | Pending |
| Content Understanding | Record API version | Record region | Pending |
| Speech | Record SDK version | Record region | Pending |

## G.5 Update Procedure

1. Check the official study guide for outline changes and record the date.
2. Pin package versions in each `labs/chNN/requirements.txt` and re-run the labs.
3. Update this appendix, the copyright page, the Preface, and chapter headers with the new **Last updated** date.
4. Record the changes in `CHANGELOG.md` and bump the version in `book.yaml`.
5. Republish the Kindle and print editions through KDP and notify readers of significant updates.
"""

F["bibliography.md"] = f"""# Bibliography

> **Last updated:** {LAST_UPDATED} · Online sources accessed in {LAST_UPDATED} unless otherwise noted.

## Official Microsoft Documentation

- Microsoft. *Study guide for Exam AI-103: Developing AI Apps and Agents on Azure*. Microsoft Learn. https://learn.microsoft.com/credentials/certifications/resources/study-guides/ai-103
- Microsoft. *Microsoft Foundry documentation*. Microsoft Learn. {L}ai-foundry/
- Microsoft. *Foundry Agent Service overview*. Microsoft Learn. {L}ai-foundry/agents/overview
- Microsoft. *Azure AI Search documentation*. Microsoft Learn. {L}search/
- Microsoft. *Retrieval-augmented generation in Azure AI Search*. Microsoft Learn. {L}search/retrieval-augmented-generation-overview
- Microsoft. *Evaluation of generative AI applications*. Microsoft Learn. {L}ai-foundry/concepts/evaluation-approach-gen-ai
- Microsoft. *Azure AI Content Safety documentation*. Microsoft Learn. {L}ai-services/content-safety/
- Microsoft. *Azure Content Understanding documentation*. Microsoft Learn. {L}ai-services/content-understanding/
- Microsoft. *Azure AI Document Intelligence documentation*. Microsoft Learn. {L}ai-services/document-intelligence/
- Microsoft. *Azure AI Language documentation*. Microsoft Learn. {L}ai-services/language-service/
- Microsoft. *Azure AI Speech documentation*. Microsoft Learn. {L}ai-services/speech-service/
- Microsoft. *Azure Well-Architected Framework: AI workloads on Azure*. Microsoft Learn. {L}well-architected/ai/
- Microsoft. *Microsoft Responsible AI Standard and principles*. https://www.microsoft.com/ai/responsible-ai

## Books and Papers

- Lewis, P., et al. (2020). "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks." *Advances in Neural Information Processing Systems 33*.
- Wei, J., et al. (2022). "Chain-of-Thought Prompting Elicits Reasoning in Large Language Models." *Advances in Neural Information Processing Systems 35*.
- Yao, S., et al. (2023). "ReAct: Synergizing Reasoning and Acting in Language Models." *International Conference on Learning Representations (ICLR)*.
- Madaan, A., et al. (2023). "Self-Refine: Iterative Refinement with Self-Feedback." *Advances in Neural Information Processing Systems 36*.
- Greshake, K., et al. (2023). "Not What You've Signed Up For: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection." *Proceedings of the 16th ACM Workshop on Artificial Intelligence and Security*.
- Cormack, G. V., Clarke, C. L. A., & Büttcher, S. (2009). "Reciprocal Rank Fusion Outperforms Condorcet and Individual Rank Learning Methods." *Proceedings of SIGIR 2009*.
- Nygard, M. (2011). "Documenting Architecture Decisions." Cognitect blog.

## Standards and Guidelines

- W3C. *Web Content Accessibility Guidelines (WCAG) 2.2*. https://www.w3.org/TR/WCAG22/
- W3C Web Accessibility Initiative. *Images Tutorial*. https://www.w3.org/WAI/tutorials/images/
- OpenTelemetry. *Semantic Conventions for Generative AI*. https://opentelemetry.io/docs/specs/semconv/gen-ai/
- C2PA. *Content Credentials specification*. https://c2pa.org/specifications/
"""

INDEX_TERMS = sorted([(g[0], g[2]) for g in GLOSSARY] + [
    ("Accessibility guidelines", "13"), ("Azure AI Search", "6, 7"), ("Azure Translator", "15"), ("Bicep", "2"),
    ("Budget alerts", "4"), ("CI/CD", "2, 8"), ("Customer-managed keys", "3"), ("Document Intelligence", "17"),
    ("Exam format", "21"), ("Fine-tuning", "1, 15"), ("Foundry Agent Service", "9–12"), ("Image generation", "14"),
    ("Microsoft Agent Framework", "11"), ("Model Context Protocol (MCP)", "9"), ("PII detection", "15"),
    ("Practice assessment", "21"), ("READ method", "20"), ("Rules engine", "11"), ("Speech translation", "16"),
    ("Tidewater Logistics (case study)", "1–22"), ("Video generation", "14"), ("Watermarking", "14, 18"),
], key=lambda t: t[0].lower())


def index_md():
    out = ["# Index", "", f"> **Last updated:** {LAST_UPDATED}", "",
           "*Preliminary index by chapter. The final print index with page numbers is generated during typesetting from "
           "index markers in the manuscript; the Kindle edition relies on search and this chapter-level index.*", ""]
    letter = ""
    for term, ch in INDEX_TERMS:
        if term[0].upper() != letter:
            letter = term[0].upper()
            out += ["", f"## {letter}", ""]
        out.append(f"- {term} — Ch. {ch}")
    return "\n".join(out) + "\n"


F["index.md"] = index_md()

F["colophon.md"] = f"""# Colophon

> **Last updated:** {LAST_UPDATED}

This book was written in Markdown and maintained in a Git repository so that every change—from a corrected command to an
updated exam objective—is versioned, reviewed, and traceable.

## Production Tools

- **Manuscript:** Markdown (CommonMark with Pandoc extensions), one file per chapter section.
- **Conversion:** Pandoc produces the EPUB 3 edition for Kindle and a print-ready PDF via a LaTeX template; see `scripts/build.sh`.
- **Diagrams:** Original SVG diagrams generated with Python scripts using a consistent palette and accessible titles and
  descriptions; converted to 300-DPI PNG for print.
- **Code listings:** Python 3.11+, formatted with Black and linted with Ruff.
- **Version control:** Git and GitHub, with tagged releases for each published edition.

## Typography

- **Body text:** Source Serif 4, 10.5 pt on 14 pt leading (print).
- **Headings:** Source Sans 3 Semibold.
- **Code:** JetBrains Mono, 8.5 pt.
All fonts are licensed under the SIL Open Font License, which permits embedding in eBooks and PDFs.

## Print Specifications (KDP)

- **Trim size:** 7.5 × 9.25 in (19.05 × 23.5 cm), a common size for technical books that keeps code listings readable.
- **Interior:** Black-and-white or premium colour; diagrams are designed to remain legible in greyscale.
- **Paper:** White.
- **Margins:** Inside 0.875 in (gutter scales with page count per KDP guidance), outside 0.625 in, top and bottom 0.75 in.
- **Cover:** Full-wrap PDF with spine width calculated from final page count using the KDP cover calculator.

## eBook Specifications

- **Format:** EPUB 3 with reflowable text, navigation document, and alt text on every image.
- **Kindle cover:** 1600 × 2560 px JPEG (1.6:1 ratio), RGB.

Composed in Bangalore, India. Last updated {LAST_UPDATED}.
"""


def main():
    for name, text in F.items():
        write(os.path.join(BM, name), text)
    print(f"back matter files: {len(F)}")


if __name__ == "__main__":
    main()
