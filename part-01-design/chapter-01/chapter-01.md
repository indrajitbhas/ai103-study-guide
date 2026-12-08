---
chapter: 1
title: "From Business Requirement to AI Architecture"
part: "Part I — Design a Dependable AI Application"
exam_domains: ['Plan and manage an Azure AI solution (25–30%)']
last_updated: "December 2026"
skills_baseline: "April 16, 2026"
---

# Chapter 1: From Business Requirement to AI Architecture

> **Last updated:** December 2026 | **Skills baseline:** AI-103 study guide, skills measured as of April 16, 2026
> **Exam domain:** Plan and manage an Azure AI solution (25–30%)

Most AI projects don't fail because a model was weak. They fail because the team picked technology before it understood the
problem. A request like "use AI to help our customers" can turn into a chat assistant, a document pipeline, a voice bot, or a
small rules engine that needs no model at all. Your job as an Azure AI engineer is to turn that request into tasks, map each
task to an AI capability, and pick the Azure services that deliver the capability at an acceptable cost and risk.

This chapter builds the vocabulary and mental model the rest of the book relies on. You'll start with the five capability
areas that the AI-103 exam is organised around. Next come the Azure building blocks that every solution sits on, then
Microsoft Foundry, the platform Microsoft recommends for building AI apps and agents. We then cover how to pick and deploy
models, when a prebuilt Foundry Tool is the better choice, which developer tools and SDKs you'll use, and the six responsible
AI principles that shape every design decision. The chapter ends with a repeatable decision framework that you'll apply to
the Tidewater Logistics scenario.

## Learning Objectives

By the end of this chapter, you will be able to:

1. Map business needs to the five AI capability areas: generative AI and agents, natural language processing, speech,
   computer vision, and information extraction.
2. Explain how tenants, subscriptions, resource groups, and resources organise an Azure AI solution.
3. Describe the Microsoft Foundry resource and project model, its four pillars (models, agents, tools, and knowledge
   through Foundry IQ), and the typical Foundry portal workflow.
4. Choose models from the model catalog, deployment types, and Foundry Tools based on capability, throughput, cost, and data
   residency.
5. Apply the six responsible AI principles and record your service choices in an architecture decision record (ADR).

## What You Will Build

Tidewater Logistics is a fictional mid-sized freight and last-mile delivery company. It has about 2,400 employees, 14
warehouses, and customers who write in English, Spanish, and Portuguese. Leadership has made a one-line request: *"Build an
AI assistant that answers customers and speeds up claims."*

Behind that sentence are three very different workloads:

- **Customer chat.** Tens of thousands of emails and web chats each month ask "Where is my parcel?" or "Am I covered for
  damage?" The answers live in a 600-page policy library and the shipment database.
- **Document processing.** Around 30,000 scanned delivery receipts, invoices, and claim forms arrive each month. Today,
  adjusters retype the data by hand, and a claim takes an average of nine working days.
- **Voice support.** Drivers and customers phone the support centres. Nobody analyses the recordings, and drivers want to
  report incidents hands-free.

In this chapter you won't write production code yet. Instead, you'll produce the **design baseline** that every later lab
builds on: a capability map, an outline of the Azure and Foundry structure, a shortlist of models and Foundry Tools, a
responsible AI review, and a dated architecture decision record. The two exercises at the end walk you through creating a
Foundry resource and project, deploying and testing a model, and writing ADR-001 for Tidewater. The full scenario is in
`assets/templates/case-study-brief.md`.

![Figure 1.1: The requirement-to-architecture workflow used throughout the book](images/fig-01-1-requirement-to-architecture.svg)

*Figure 1.1: The requirement-to-architecture workflow used throughout the book*

## 1.1 Mapping AI Capabilities to Business Needs

*Artificial intelligence* is a loose term for software that does things we normally associate with human abilities: reading,
listening, seeing, reasoning, and holding a conversation. For an engineer, a better definition is a short list of
**capability areas**, each with its own services, design patterns, and exam questions. The AI-103 skills outline groups
practical AI work into five of them.

**Generative AI and agents.** Large language models (LLMs) produce new content—text, code, images—in response to a prompt.
Pair a model with *instructions* (what it should do and how it should behave) and *tools* (functions, searches, or APIs it may
call), and you have an **agent**: software that can reason about a goal, decide which tool to use, take an action, and
continue until the task is done. Agentic AI is the main focus of modern AI development and the largest single domain on the
exam.

**Natural language processing (NLP).** NLP extracts meaning from written language. Typical tasks include detecting language,
scoring sentiment, recognising entities such as names and order numbers, classifying text into categories, and summarising
long documents. Generative models can do many of these jobs, but purpose-built NLP services are often cheaper, faster, and
more consistent for high-volume, well-defined tasks.

**Speech.** Speech recognition converts spoken audio to text. Speech synthesis does the reverse and produces natural-sounding
voices. Transcription, real-time captioning, and speech translation build on both. Speech is increasingly a *modality* for
agents—a way to talk to them—not just a standalone feature.

**Computer vision.** Vision workloads interpret images and video: describing a scene, detecting objects, reading printed
text, or answering questions about a picture. Modern *multimodal* models accept images alongside text, so a single model can
look at a photo and reason about it in natural language.

**Information extraction.** Many business processes run on documents: invoices, receipts, contracts, and forms. Information
extraction combines optical character recognition (OCR), layout analysis, and field extraction to turn unstructured files
into structured data that applications and agents can use. It also feeds grounding pipelines that give generative models
trustworthy source content.

*Table 1.1: AI capability areas and Tidewater examples*

| Capability area | What it does | Tidewater example |
|---|---|---|
| Generative AI and agents | Generates content; reasons over goals; calls tools to act | A support agent that looks up shipments, cites policy, and drafts claim decisions for approval |
| Natural language processing | Analyses text for sentiment, entities, categories, summaries | Flag angry emails, extract order numbers, and route messages by intent and language |
| Speech | Recognises, synthesises, transcribes, and translates speech | Transcribe and summarise call recordings; give drivers a hands-free voice channel |
| Computer vision | Interprets images and video; supports multimodal reasoning | Classify parcel-damage photos and read shipping labels |
| Information extraction | Pulls fields and structure from documents and forms using OCR | Extract claim number, date, and totals from scanned delivery receipts and invoices |

![Figure 1.2: The five AI capability areas mapped to the Tidewater assistant](images/fig-01-2-ai-capabilities.svg)

*Figure 1.2: The five AI capability areas mapped to the Tidewater assistant*

Notice that Tidewater's "single assistant" draws on **all five** areas. That's normal. Real solutions are compositions, and
the exam often describes a scenario that mixes modalities and then asks which service fits *one* part of it. Get into the
habit of splitting every requirement into tasks and labelling each task with its capability area before you think about
products.

> **Exam Tip:** When a scenario describes a narrow, repetitive task with a fixed output—sentiment labels, language
> detection, invoice fields—consider a prebuilt capability before a general-purpose LLM. When it describes open-ended
> reasoning, multi-step work, or tool use, think generative AI and agents.

## 1.2 Azure Fundamentals for AI Engineers

Every AI service you'll use in this book is an Azure resource, so you need a working model of how Azure organises things.
Four levels matter.

![Figure 1.3: The Azure hierarchy: tenant, subscription, resource group, and resource](images/fig-01-3-azure-hierarchy.svg)

*Figure 1.3: The Azure hierarchy: tenant, subscription, resource group, and resource*

*Table 1.2: Levels of the Azure hierarchy*

| Level | Purpose | Tidewater example |
|---|---|---|
| **Tenant** | A dedicated Microsoft Entra ID directory that holds the organisation's users, groups, and app identities | `tidewaterlogistics.onmicrosoft.com` |
| **Subscription** | A billing and management boundary, linked to one tenant; it carries quotas such as model throughput limits | `Tidewater-AI-NonProd` and `Tidewater-AI-Prod` |
| **Resource group** | A logical container for resources that share a lifecycle, access policy, and tags | `rg-tidewater-dev` holds everything for the development environment |
| **Resource** | An individual service instance you create and pay for | A Foundry resource, an Azure AI Search service, a storage account |

A few consequences of this hierarchy show up repeatedly in design work and on the exam:

- **Access control is inherited.** A role assigned at subscription scope applies to every resource group and resource
  below it. Assign roles at the narrowest scope that works—usually the resource group or the individual resource.
- **Quotas are per subscription and region.** Model throughput quotas are allocated per subscription, per region, and per
  model. Separating production and non-production subscriptions stops a runaway test from consuming production capacity.
- **Resource groups define cleanup.** Deleting a resource group deletes everything in it. That's why every lab in this book
  uses a dedicated resource group.
- **Region matters.** Each resource lives in an Azure region. Model availability, data residency, and latency all depend on
  the region you choose.

You can create and manage resources interactively in the **Azure portal** at `https://portal.azure.com`, a web interface
for browsing, creating, configuring, and monitoring everything in your subscriptions. The portal is ideal for learning and
exploration. For repeatable environments, create resources **programmatically** with the Azure CLI, Azure PowerShell,
infrastructure-as-code templates (Bicep, ARM, or Terraform), or the Azure SDKs. For example, these Azure CLI commands create
a resource group and a Foundry resource that supports projects:

```bash
az group create --name rg-tidewater-dev --location eastus2

az cognitiveservices account create \
  --name tidewater-foundry --resource-group rg-tidewater-dev \
  --kind AIServices --sku S0 --location eastus2 \
  --custom-domain tidewater-foundry --allow-project-management
```

Chapter 2 turns commands like these into a Bicep template and a CI/CD pipeline. For now, remember the principle: explore in
the portal, and deliver from code. CLI parameters change between releases, so check `az cognitiveservices account create
--help` and the versions recorded in Appendix G.

## 1.3 Microsoft Foundry: The AI Development Platform

You *could* build Tidewater's assistant by creating individual AI resources one by one and writing glue code between them.
For all but the simplest solutions, though, Microsoft recommends **Microsoft Foundry**: a platform-as-a-service (PaaS)
offering on Azure for building, testing, deploying, and operating AI applications and agents. Foundry pulls models,
agents, tools, and data connections into a single managed workspace with shared security, governance, and monitoring, so
your team spends its time on the solution rather than on infrastructure plumbing.

Foundry rests on **four pillars**:

1. **Models.** Foundry Models is a catalog of thousands of models from Microsoft, OpenAI, and other providers. It includes
   the GPT-5 family, Microsoft's own MAI models, Anthropic Claude, and models from providers such as Mistral, Meta (Llama),
   and many open-source communities. You deploy the models you need and call them through a project endpoint.
2. **Agents.** Foundry takes an *agent-first* approach. An agent is a named configuration that combines an LLM,
   instructions, and tools to automate tasks and collaborate with users or other agents. Agents are built and run with the
   **Foundry Agent Service**, which handles conversation state, reasoning loops, tool calling, and multi-agent coordination.
3. **Tools.** Agents act through tools. Some are built in, such as web search and a code interpreter. Others are custom or
   third-party tools connected through the **Model Context Protocol (MCP)**. Foundry also offers **Foundry Tools**, a suite
   of prebuilt AI services for language, speech, translation, and document and content understanding (Section 1.5).
4. **Knowledge.** Agents give better answers when they're grounded in your organisation's data. **Foundry IQ** gives a
   project a single, central, MCP-based knowledge connection that can span multiple sources. It's *permission-aware*, so
   users only get answers from content they're allowed to see. It also uses *agentic retrieval*: the model plans and runs
   several sub-queries to answer complex questions.

At runtime, every Foundry solution follows a simple **client–server** pattern. Your application, whether a web app, a Python
script, or a Teams bot, is the client. It sends authenticated requests over HTTPS to endpoints hosted in your Foundry
resource, and the service returns completions, agent responses, or analysis results. The client never hosts the model.
That's why throughput quotas, network access rules, and authentication are configured on the Azure side.

### Foundry Resources and Projects

Foundry uses a two-level structure (Figure 1.4).

The **Foundry resource** is the Azure resource you create in a resource group. It provides the shared cloud services:
compute, storage, networking settings, model quotas, and the endpoints for Foundry Tools. Security and governance settings
are applied here, and the billing for everything inside it rolls up to it.

A **Foundry project** is a child of the resource. It's where developers do their day-to-day work, and it organises the
assets for one AI solution:

- **Models:** the model deployments the solution uses. You reach them through the project endpoint with the Microsoft
  Foundry SDK, or through the OpenAI-compatible endpoint with OpenAI SDKs.
- **Agents:** agent definitions built with the Foundry Agent Service and consumed through the project endpoint.
- **Tools:** built-in tools, MCP connections, and access to the Foundry Tools hosted in the parent resource.
- **Knowledge:** Foundry IQ knowledge connections, plus connections to data sources such as Azure AI Search and Azure
  Storage.

A Foundry resource can host **one or more projects**, and one of them is designated the **default project**. Tidewater might
use one resource per environment, with a project for the support assistant and another for the claims-extraction pipeline.
Each project keeps its own assets and access, and they all share the parent resource's quota and configuration. This split
gives teams enough isolation to work independently with very little administrative overhead.

![Figure 1.4: A Foundry resource hosts shared services and one or more projects](images/fig-01-4-foundry-resource-project.svg)

*Figure 1.4: A Foundry resource hosts shared services and one or more projects*

> **Note:** This book uses the current Foundry project architecture. Older *classic* Foundry projects used a hub-based
> design with separate hub and project resources. You may still see these in existing environments and documentation. For
> new work, create a Foundry resource with Foundry projects.

### The Foundry Portal

The **Foundry portal** (`https://ai.azure.com`) is the web interface for working with Foundry projects. Most projects start
here. In the portal you can:

- Find, compare, deploy, and test models.
- Create and test agents.
- Add MCP connections to tools and Foundry IQ knowledge sources.
- Explore and try Foundry Tools.
- Manage resource configuration and user access.
- Find the endpoints and keys that client applications need.

The typical first-day workflow runs from discovery to integration (Figure 1.5). Sign in to the portal and pick or create a
project. Next, find a model in the catalog and read its model card. Deploy it, then test it in the **playground**, an
interactive chat window where you can adjust instructions and parameters without writing code. Finally, copy the endpoint
and authentication details and call the deployment from your own code. Exercise 1.1 takes you through each of these steps.

![Figure 1.5: From model discovery to a working client application](images/fig-01-5-foundry-portal-workflow.svg)

*Figure 1.5: From model discovery to a working client application*

The portal is excellent for exploring, but anything you do there can also be automated. The **Microsoft Foundry SDK**
creates and manages project assets from scripts or CI/CD pipelines, which is how a professional team keeps its development,
test, and production projects consistent. The portal is moving to a new interface, so menu names may differ slightly from
the descriptions in this book. The concepts don't change.

## 1.4 The Model Catalog and Deployment

### Exploring the Model Catalog

The **model catalog** is the central place in Foundry to discover models. You can filter it by:

- **Collection or source:** who provides the model, such as Microsoft, OpenAI, Anthropic, Mistral, Meta, or Hugging Face.
- **Inference task:** chat completion, embeddings, image generation, speech, and so on.
- **Capabilities:** for example reasoning, tool calling, multimodal input, or long context.
- **Deployment options and licence:** how the model can be hosted and under what terms.

Each entry has a **model card** describing intended use, supported languages, context window, limitations, and safety
evaluations. Benchmarks and leaderboards help you compare candidates on quality, cost, and speed. Public benchmarks are only
a starting point, though. Always test shortlisted models on prompts that reflect your own workload (Chapter 8 shows how).

The catalog distinguishes two broad groups:

- **Models sold directly by Azure** are hosted and billed by Microsoft through your Azure subscription and covered by
  Microsoft's product terms and support. They include the OpenAI GPT families and Microsoft's MAI models, among others.
- **Models from partners and community** come from third-party providers and open-source communities. Their licences,
  terms, and deployment options vary by provider, so check the model card before you commit to one in an enterprise design.

![Figure 1.6: Model and tool families available in Microsoft Foundry](images/fig-01-6-model-selection.svg)

*Figure 1.6: Model and tool families available in Microsoft Foundry*

Choosing a model means matching a **model family** to each task. *Frontier LLMs* handle broad, open-ended generation.
*Reasoning models* spend extra compute on multi-step problems such as planning or complex analysis, at the cost of higher
latency. *Small language models (SLMs)* are cheaper and faster for narrow tasks such as classification or routing.
*Multimodal models* accept images or audio alongside text. *Embedding models* turn text into vectors for semantic search.
And for many well-defined tasks, a *Foundry Tool* beats all of them. A good rule: **choose the smallest or most specialised
option that meets the quality bar**, and move up only when evaluation shows you need to.

### Deploying Models

You can't call a catalog model until you **deploy** it. A deployment is a named, configured instance of a specific model
version in your Foundry resource. Your code refers to the *deployment name*, not the model name. That lets you upgrade the
model behind a deployment without changing client code. When you create a deployment, you choose a **deployment type**,
which controls where requests are processed and how you pay.

*Table 1.3: Model deployment types compared*

| Deployment type | How it works | Best for |
|---|---|---|
| **Global Standard** | Pay per token; Azure routes each request to available capacity anywhere in its global infrastructure | Most new workloads; the highest default quotas |
| **Data Zone Standard** | Pay per token; processing stays inside a defined data zone (for example, the EU or the US) | Workloads with regional data-processing requirements |
| **Standard (regional)** | Pay per token; processing happens in the resource's region | Strict single-region residency needs |
| **Provisioned throughput** (global, data zone, or regional) | You reserve model capacity in provisioned throughput units (PTUs) for a fixed fee | High, steady volume that needs predictable latency |
| **Global Batch** / **Data Zone Batch** | Asynchronous jobs processed within a target window (typically 24 hours) at a lower price | Large offline jobs such as bulk classification or evaluation |

For the global and data zone types, Microsoft states that data stored at rest stays in your resource's geography, while
inference processing may happen elsewhere within the global or data-zone boundary. If a requirement says *"processing must
remain in the EU,"* Data Zone Standard (EU) or a regional deployment is the answer. Global Standard is not.

### Quotas, Rate Limits, and Throttling

Standard deployments are rate-limited in **tokens per minute (TPM)**. Your subscription receives a TPM quota per region,
per model, and per deployment type. You allocate part of that quota to each deployment, and a matching
**requests-per-minute (RPM)** limit is applied with it. When traffic exceeds the allocation, the service **throttles**
requests and returns HTTP **429 Too Many Requests**, usually with a header that tells the client how long to wait before
retrying.

Good designs expect throttling rather than treating it as a surprise:

- Retry with **exponential backoff** and respect the retry-after header. The Azure SDKs do much of this for you.
- Spread load across several deployments or regions, or move steady, high-volume traffic to **provisioned throughput**.
- Send non-urgent bulk work to **batch** deployments.
- Keep prompts lean and cap output length. Fewer tokens per request means more requests per minute.
- Monitor usage and request a **quota increase** before a launch, not after.

For Tidewater, the customer chat (bursty, latency-sensitive) suits a Global or Data Zone Standard deployment. The nightly
re-classification of the email archive belongs on a batch deployment. Chapter 4 goes deeper into capacity planning and cost.

> **Exam Tip:** A 429 response points to quota or rate limits, not an authentication failure (401/403). If a scenario wants
> predictable latency at sustained high volume, think provisioned throughput. If it wants the lowest cost for work that
> isn't time-sensitive, think batch.

## 1.5 Foundry Tools

Generative models and agents get the headlines, but plenty of business tasks are already solved by mature, prebuilt AI.
**Foundry Tools** are ready-to-use APIs and models for common AI tasks, hosted in your Foundry resource. Because they're
specialised, they're often **more cost-effective and more predictable** than asking a general-purpose agent to do the same
job. They also return consistent, structured output that is easy to test.

*Table 1.4: Foundry Tools and when to use them*

| Tool | What it provides | Use it when… | Tidewater use |
|---|---|---|---|
| **Azure Language** | Entity extraction, sentiment analysis, summarisation, PII detection, plus conversational language understanding and question answering | You need consistent text analytics at volume | Score email sentiment, extract order numbers, and redact personal data before storage |
| **Azure Speech** | Speech to text, text to speech, and real-time live speech for conversational apps and agents | Users speak or listen, or audio must be transcribed | Transcribe call recordings and power the driver voice channel |
| **Azure Translator** | Text translation across a large number of languages using state-of-the-art language models | You need reliable, scalable translation | Translate Portuguese and Spanish tickets for English-speaking adjusters |
| **Azure Document Intelligence** | Prebuilt and custom models that extract fields from complex documents such as invoices, receipts, and forms | The documents have a known structure and you need specific fields | Pull totals, dates, and claim numbers from delivery receipts and invoices |
| **Azure Content Understanding** | Multimodal content analysis that extracts data from documents, images, video, and audio into structured output | Content is mixed or multimodal, or you want analyzers that produce clean, grounded output | Analyse claim packets that combine forms, damage photos, and voice notes |

To use a Foundry Tool, your client application connects to the **tool-specific endpoint** in your Foundry resource and
authenticates with either a resource key or, preferably, **Microsoft Entra ID token-based authentication**. You then call the
tool through its SDK or REST API. Several tools also offer a configuration and testing experience in the Foundry portal,
which is a quick way to check whether a prebuilt model handles your data before you write any code.

You'll still see older names in documentation, APIs, and SDK packages. Foundry Tools were previously called **Azure AI
Services**, and before that **Azure Cognitive Services**. Some tools can still be provisioned as separate Azure resources
outside a Foundry resource. For new projects, use the tools that come with your Foundry resource so that security, networking,
and billing stay in one place.

> **Exam Tip:** Fixed-layout documents with known fields point to Document Intelligence. Mixed content types—documents with
> images, video, or audio—and a need for grounded structured output point to Content Understanding. Plain sentiment or entity
> extraction at scale points to Azure Language rather than an LLM prompt.

## 1.6 Developer Tools and SDKs

The Foundry portal covers a lot, but production AI solutions are software. You write code, test it, version it, and deploy
it through pipelines.

### Development Environments

Choose an environment that supports your languages and SDKs and that your team is comfortable with. **Visual Studio** is a
full IDE that suits developers focused on .NET and Windows applications. **Visual Studio Code (VS Code)** is a lightweight,
cross-platform editor that suits developers working across Python, JavaScript, and other open-source stacks. Both work well
for building AI applications on Azure, and this book uses VS Code with Python.

The **Foundry Toolkit for Visual Studio Code** extension brings key Foundry tasks into the editor. With it you can:

- Browse and manage project resources, including deployed models, agents, connections, and vector stores.
- Deploy models from the model catalog.
- Test models and agents in integrated playgrounds.
- Configure declarative and hosted agents with a visual designer and YAML files.
- Generate the code that connects agents to your applications.

**GitHub** provides source control, pull-request reviews, issue tracking, and GitHub Actions for CI/CD. That's where
Tidewater's prompts, agent definitions, and infrastructure templates will live from Chapter 2 onward. Visual Studio and VS
Code both integrate natively with GitHub and with **GitHub Copilot**, an AI pair programmer that suggests code, explains
unfamiliar APIs, and drafts tests. Treat Copilot's suggestions the way you'd treat any colleague's code: review them,
especially around security and authentication.

### Languages, SDKs, and APIs

You can build Azure AI solutions in C#, Python, JavaScript/TypeScript, Java, and other languages. Whatever the language, you'll
use three families of libraries.

*Table 1.5: SDKs and APIs for Foundry development*

| Library | Connects to | Use it for |
|---|---|---|
| **Microsoft Foundry SDK** | The Foundry project endpoint | Foundry-specific assets: agents, Foundry IQ knowledge, connections, evaluations, and getting an authenticated OpenAI client for the project |
| **OpenAI API** (via OpenAI SDKs) | The OpenAI-compatible endpoint of your Foundry resource | Chat and responses apps built on Foundry models that support OpenAI syntax |
| **Foundry Tools SDKs** (and REST APIs) | Tool-specific endpoints in the Foundry resource | Azure Language, Speech, Translator, Document Intelligence, and Content Understanding |

Here is the smallest useful example: a Python script that connects to a Foundry project with keyless authentication and
sends one request to a model deployment. Replace the endpoint and deployment name with your own values from Exercise 1.1.

```python
# pip install azure-identity azure-ai-projects openai
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

project = AIProjectClient(
    endpoint="https://tidewater-foundry.services.ai.azure.com/api/projects/support-assistant",
    credential=DefaultAzureCredential(),          # uses your az login identity; no keys in code
)

openai_client = project.get_openai_client()       # OpenAI-compatible client scoped to the project
response = openai_client.responses.create(
    model="chat-main",                            # the *deployment* name, not the model name
    input="In two sentences, explain what a delivery receipt proves.",
)
print(response.output_text)
```

And a Foundry Tools call, using the Azure Language SDK to score sentiment on a customer email:

```python
# pip install azure-identity azure-ai-textanalytics
from azure.identity import DefaultAzureCredential
from azure.ai.textanalytics import TextAnalyticsClient

language = TextAnalyticsClient(
    endpoint="https://tidewater-foundry.cognitiveservices.azure.com/",
    credential=DefaultAzureCredential(),
)
result = language.analyze_sentiment(["My parcel arrived crushed and nobody answers the phone."])[0]
print(result.sentiment, result.confidence_scores)
```

Both snippets authenticate with `DefaultAzureCredential`, which picks up your Azure CLI sign-in on a laptop and a managed
identity in Azure, so no secrets ever appear in code. SDK method names change between versions. Appendix G records the
package versions the labs were tested with, and Chapter 3 covers the role assignments that keyless access needs.

## 1.7 Responsible AI Principles

AI systems are probabilistic. They learn from data, produce outputs with varying confidence, and can sound authoritative
even when they're wrong. Their human-like interaction style makes them easy to use, but it also invites people to trust them
more than they should. A wrong answer about a refund, a biased damage assessment, or a leaked customer address can harm real
people. Engineers therefore have to consider responsible use from the very first design sketch, not as a final checklist.
Microsoft frames this with six principles, and the AI-103 exam expects you to turn each one into concrete controls.

![Figure 1.7: The six responsible AI principles applied throughout the book](images/fig-01-7-responsible-ai.svg)

*Figure 1.7: The six responsible AI principles applied throughout the book*

*Table 1.6: Responsible AI principles in practice*

| Principle | What it means | What it looks like for Tidewater |
|---|---|---|
| **Fairness** | AI should treat all people fairly and avoid bias based on gender, ethnicity, language, or other factors | Evaluate claim recommendations separately for English, Spanish, and Portuguese customers and for each region, and investigate any gaps |
| **Reliability and safety** | AI should behave reliably and safely, be tested rigorously, and apply thresholds to confidence scores | Send low-confidence document extractions to a human; enable content filters; test before every release |
| **Privacy and security** | AI should protect personal data during training, inference, and storage | Redact personal data in transcripts; use keyless authentication and private networking; restrict who can read call recordings |
| **Inclusiveness** | AI should empower everyone, regardless of ability or background | Offer voice and text channels, support three languages, and include diverse users in testing |
| **Transparency** | Users should understand the system's purpose, how it works, and its limits | Tell customers they're chatting with an AI assistant, show citations, and explain how their data is used and retained |
| **Accountability** | People remain accountable for AI systems, within a governance framework | A named owner approves prompt and model changes; refunds above USD 500 require human approval; agent actions are logged |

Some practical implications to keep in mind as you read the rest of the book:

- **Fairness needs measurement, not good intentions.** Tooling helps, but only representative data and evaluation broken
  down by user group reveal unfair behaviour. Plan those evaluation slices at design time.
- **Reliability is a threshold decision.** Every confidence score needs a policy: above the threshold, automate; below it,
  escalate to a person. The exam frequently tests this "human in the loop" pattern.
- **Transparency includes data use.** If a system processes images, voices, or personal records, users must know how that
  data is used, how long it's kept, and who can see it.
- **Accountability can't be delegated to the model.** Even a highly autonomous agent operates under rules defined by the
  people who built it. Their decisions must be documented, approved, and auditable.

Chapter 18 turns these principles into lifecycle controls, and `assets/templates/rai-impact-assessment.md` provides the
assessment template used in the capstone.

## 1.8 From Requirements to Architecture: A Decision Framework

You now have the pieces. This section puts them together into a repeatable way of moving from a business sentence to a
defensible service choice. Work through the questions below for **each task** in your inventory, in order, and stop at the
first answer that satisfies the requirement (Figure 1.8).

![Figure 1.8: Questions that turn a requirement into a service choice](images/fig-01-8-service-decision-flow.svg)

*Figure 1.8: Questions that turn a requirement into a service choice*

1. **Can an exact rule do it?** If the logic is deterministic—*"reject the claim if the invoice total exceeds the policy
   limit"*—write code. A model adds cost and inconsistency to arithmetic and policy checks.
2. **Does a prebuilt Foundry Tool fit?** Sentiment, PII detection, translation, transcription, and field extraction from
   known document types are solved problems. A Foundry Tool is usually cheaper, faster, and easier to govern.
3. **Does the answer depend on your own data?** If the model must know Tidewater's policies or shipments, plan for
   **grounding**: Foundry IQ knowledge or a retrieval index. Don't rely on the model's training data, and don't fine-tune
   just to teach it facts that change monthly.
4. **Does it need to take actions or run multiple steps?** If the task involves deciding, looking things up, and acting
   (checking a shipment, then drafting a claim decision), build an **agent** with explicit tools and approval points.
5. **Which model is the smallest that passes?** Shortlist candidates from the model catalog, test them on representative
   prompts, and pick the smallest or cheapest one that meets your quality bar.
6. **Which deployment type?** Match the traffic pattern and residency needs: standard for bursty interactive traffic,
   provisioned for steady high volume, batch for offline jobs, and data zone or regional for residency constraints.

Then apply two cross-cutting checks to the whole design: a **responsible AI review** against the six principles, and a
**structure check** that places each component in the right subscription, resource group, Foundry resource, and project.

Applied to Tidewater, the framework produces the following first-cut architecture.

*Table 1.7: Tidewater requirement-to-service map*

| Requirement | Capability area | Service choice | Rejected alternative and why |
|---|---|---|---|
| Answer policy and shipment questions in chat, with citations | Generative AI and agents | Foundry agent with a GPT-family chat deployment (Data Zone Standard), grounded through Foundry IQ | Fine-tuning on policies: they change monthly and citations would be lost |
| Route emails by intent and urgency; detect sentiment and PII | Natural language processing | Azure Language | An LLM prompt for every email: higher cost and less consistent labels at 60,000 emails a month |
| Translate Spanish and Portuguese tickets | Natural language processing | Azure Translator | Manual translation: too slow for the claim-cycle target |
| Extract fields from delivery receipts and invoices | Information extraction | Azure Document Intelligence (prebuilt invoice/receipt models, custom model for receipts) | A multimodal LLM per page: harder to validate field-level accuracy |
| Analyse mixed claim packets (forms, photos, voice notes) | Information extraction, vision | Azure Content Understanding | Separate tools glued together by hand: more code to maintain |
| Classify damage photos | Computer vision | Multimodal model in Foundry Models, with human review of severe cases | Fully automatic decisions: violates the reliability principle |
| Transcribe calls; voice channel for drivers | Speech | Azure Speech (batch transcription, real-time speech for the voice agent) | Text-only support: excludes drivers who need hands-free access |
| Decide refunds above USD 500 | — (business rule) | Deterministic rule plus human approval in the agent workflow | Letting the model decide: fails accountability |

Every row in this table is a decision that someone may question later, when a new model appears, prices change, or an
auditor asks why. That's what the **architecture decision record** is for. An ADR captures the context, the decision, the
options you considered, the consequences, and—importantly in a field that changes every few months—the **date** and a
**review-by date**. Exercise 1.2 asks you to write ADR-001 for Tidewater using `assets/templates/adr-template.md`. Chapters 2
to 4 then build, secure, and size the environment this table describes.

> **Exam Tip:** Scenario questions often include an answer that adds generative AI where a rule or a prebuilt tool would
> do the job exactly. Unless the scenario needs open-ended reasoning or generation, that option is usually a distractor.

## Key Takeaways

- Split every business request into tasks, and label each task with one of the five capability areas: generative AI and
  agents, NLP, speech, computer vision, or information extraction.
- Azure organises everything as **tenant → subscription → resource group → resource**. Access is inherited downward, quotas
  are per subscription and region, and deleting a resource group removes everything in it.
- **Microsoft Foundry** is the recommended PaaS for AI apps and agents. Its four pillars are models, agents, tools, and
  knowledge through **Foundry IQ**.
- A **Foundry resource** provides shared services, quotas, and Foundry Tools endpoints. **Foundry projects** organise a
  solution's models, agents, tools, and knowledge, and one project is the default.
- The **Foundry portal** workflow is: find a model in the catalog → deploy it → test it in the playground → copy the endpoint
  → call it from code. The Microsoft Foundry SDK automates the same steps.
- Code calls a **deployment name**. The deployment type—Global Standard, Data Zone Standard, regional Standard, provisioned,
  or batch—determines where processing happens and how you pay.
- Standard deployments are limited in **tokens per minute**. Exceeding the limit returns **HTTP 429**, which you handle
  with backoff, load distribution, batch, provisioned throughput, or a quota increase.
- **Foundry Tools** (Azure Language, Speech, Translator, Document Intelligence, Content Understanding) are often cheaper and
  more predictable than an LLM for well-defined tasks.
- Build with VS Code and the **Foundry Toolkit**, GitHub, and GitHub Copilot. Use the **Microsoft Foundry SDK**, the
  **OpenAI API**, and the **Foundry Tools SDKs**, with keyless authentication through `DefaultAzureCredential`.
- The six responsible AI principles—fairness, reliability and safety, privacy and security, inclusiveness, transparency,
  and accountability—must become concrete controls. Record your decisions in dated ADRs.

## Exam Skills Covered

This chapter introduces the following areas of the AI-103 skills outline (paraphrased; always confirm against the current
official study guide):

| Exam domain | Skill (paraphrased) | Where in this chapter |
|---|---|---|
| Plan and manage an Azure AI solution | Choose a suitable model for each task, including LLMs, small language models, multimodal models, and Foundry Tools | 1.1, 1.4, 1.5, 1.8 |
| Plan and manage an Azure AI solution | Choose Foundry services for generative tasks, grounding, vector search, agent workflows, and multimodal processing | 1.3, 1.5, 1.8 |
| Plan and manage an Azure AI solution | Set up AI solutions in Foundry: resources, projects, and deployment options | 1.2, 1.3, 1.4 |
| Plan and manage an Azure AI solution | Manage quotas, rate limits, and cost | 1.4 |
| Plan and manage an Azure AI solution | Implement responsible AI across generative and agentic systems | 1.7 |
| Implement generative AI and agentic solutions | Connect applications to Foundry projects with SDKs | 1.6 |

## Further Reading

- [Microsoft Learn training module: Plan and prepare to develop AI solutions on Azure](https://learn.microsoft.com/training/modules/prepare-azure-ai-development/) —
  the official module this chapter's topics follow. Each unit offers a text-and-images view and a video view.
  - [Microsoft Foundry for AI](https://learn.microsoft.com/training/modules/prepare-azure-ai-development/4-azure-ai-foundry)
  - [Foundry Tools](https://learn.microsoft.com/training/modules/prepare-azure-ai-development/3-azure-ai-services)
  - [Developer tools and SDKs](https://learn.microsoft.com/training/modules/prepare-azure-ai-development/5-tools-and-sdks)
  - [Responsible AI](https://learn.microsoft.com/training/modules/prepare-azure-ai-development/6-responsible-ai)
- [What is Microsoft Foundry?](https://learn.microsoft.com/azure/foundry/what-is-foundry) — platform overview and
  current terminology.
- [What is Microsoft Foundry? (classic)](https://learn.microsoft.com/azure/foundry-classic/what-is-foundry) — for
  hub-based projects you may meet in existing environments.
- [Microsoft Foundry SDK overview](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview) — client libraries
  for projects, agents, and knowledge.
- [Azure OpenAI in Foundry Models: latest API](https://learn.microsoft.com/azure/foundry/openai/latest) — the OpenAI
  API surface for Foundry models.
- [Foundry Tools SDK and REST references](https://learn.microsoft.com/azure/ai-services/reference/sdk-package-resources) —
  packages for Language, Speech, Translator, Document Intelligence, and Content Understanding.
- [Foundry Toolkit for Visual Studio Code](https://code.visualstudio.com/docs/intelligentapps/overview) and
  [GitHub Copilot in VS Code](https://code.visualstudio.com/docs/copilot/overview).
- [Microsoft responsible AI](https://www.microsoft.com/ai/responsible-ai) — principles, standards, and transparency notes.
- [AI-103 study guide](https://learn.microsoft.com/credentials/certifications/resources/study-guides/ai-103) — the
  authoritative, frequently updated list of skills measured.

---

*Continue with the hands-on labs in `exercises.md`, then test yourself with `review-questions.md`.*

**Next:** Chapter 2 turns this design into a working, automated Foundry environment.
