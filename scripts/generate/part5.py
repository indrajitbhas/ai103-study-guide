PLAN = "Plan and manage an Azure AI solution (25–30%)"
GEN = "Implement generative AI and agentic solutions (30–35%)"
EXT = "Implement information extraction solutions (10–15%)"
L = "https://learn.microsoft.com/azure/"

CHAPTERS = [
dict(
num=17, title="Turn Documents into Usable Information", domains=[EXT],
intro="""Invoices, bills of lading, customs declarations, and contracts drive business processes, yet they arrive as PDFs,
scans, and photos. This chapter shows how to convert them into clean, structured, grounded information using multimodal
pipelines that combine OCR, layout analysis, and field extraction. You will build Content Understanding analyzers that output
structured JSON or markdown for agents and RAG, and compare them with Document Intelligence models.""",
objectives=[
"Extract text, layout, tables, and fields with OCR and layout analysis.",
"Build Content Understanding analyzers that produce structured fields and markdown output.",
"Choose between Content Understanding, Document Intelligence prebuilt models, and custom models.",
"Produce clean, grounded document representations for agents and RAG pipelines.",
"Validate extracted data with confidence scores and human review.",
],
exam_refs=[
"Extracting information with multimodal pipelines combining OCR, layout analysis, and field extraction",
"Producing clean, grounded representations for agents and RAG with Content Understanding",
"Implementing analyzers that generate structured or markdown outputs for downstream reasoning",
],
scenario="""Tidewater processes thousands of bills of lading and customs invoices each week, many of them scanned at
different depots. You will build a document pipeline that classifies incoming files, extracts shipper, consignee, container
numbers, line items, and totals, converts each document to markdown for the knowledge index, and routes low-confidence fields
to a human reviewer before the data reaches the ERP system or the agents.""",
sections=[
("Document Processing Building Blocks",
"""This section explains OCR, layout analysis (paragraphs, tables, selection marks, reading order), and field extraction, and
how they combine in modern multimodal pipelines.""",
"You will compare outputs from layout models and generative analyzers on the same documents."),
("Content Understanding Analyzers",
"""Here you define analyzers with field schemas, descriptions, and extraction methods (extract, generate, classify). You will
produce both structured JSON and markdown representations.""",
"You will learn how confidence and grounding information link each field to its location in the source."),
("Choosing the Right Document Service",
"""This section compares Content Understanding with Document Intelligence prebuilt models (invoices, receipts, IDs), custom
extraction models, and classification models, using a decision table based on document variability and required precision.""",
"You will consider cost, throughput, and the number of labelled samples required."),
("Feeding Agents and RAG",
"""Clean document representations improve downstream reasoning. This section converts documents to markdown that preserves
headings and tables, indexes them for retrieval, and exposes extraction as an agent tool.""",
"You will see how grounding metadata supports citations back to the exact page and region."),
("Validation and Human Review",
"""The final section applies confidence thresholds, business-rule validation (for example, line items summing to totals), and
a review interface for exceptions.""",
"You will measure straight-through processing rate and field-level accuracy over time."),
],
tips=[
"For standard document types such as invoices and receipts, prebuilt models are often the quickest correct answer; highly variable layouts with custom fields point toward Content Understanding or custom models.",
"Markdown output preserves structure (headings, tables) that improves chunking and grounding for RAG.",
],
takeaways=[
"Modern document pipelines combine OCR, layout, and field extraction.",
"Content Understanding analyzers produce structured JSON and markdown with grounding.",
"Choose services based on document variability, precision needs, and labelled data.",
"Markdown representations improve RAG chunking and citations.",
"Confidence thresholds and rule validation route exceptions to human review.",
],
reading=[
("Azure Content Understanding overview", L + "ai-services/content-understanding/overview"),
("Azure AI Document Intelligence documentation", L + "ai-services/document-intelligence/"),
("Document Intelligence layout model", L + "ai-services/document-intelligence/prebuilt/layout"),
],
figures=[
dict(file="fig-17-1-document-pipeline.svg", kind="flow", title="Document extraction pipeline",
     caption="Multimodal document extraction with human review",
     nodes=["Incoming document", "Classify type", "OCR and layout", "Field extraction", "Validation rules", "Confidence check", "Human review", "ERP, index, agents"]),
dict(file="fig-17-2-service-choice.svg", kind="layers", title="Choosing a document service",
     caption="Decision layers for selecting a document-processing service",
     nodes=["Standard document type: use a prebuilt model", "Fixed layout with custom fields: use a custom extraction model", "Variable layouts or generated fields: use a Content Understanding analyzer", "Markdown needed for RAG: use layout or analyzer markdown output"]),
],
exercises=[
dict(title="Build a Bill of Lading Analyzer",
     objective="Extract structured fields and markdown from scanned bills of lading.",
     time="60 minutes",
     prereq=["A Content Understanding-enabled Foundry resource", "Sample documents in `labs/ch17/docs/`"],
     steps=[
        "Define an analyzer schema with shipper, consignee, container numbers (array), line items (table), and total weight.",
        "Add field descriptions that explain formats and synonyms.",
        "Analyse the samples and save JSON and markdown outputs.",
        "Compare extracted values with the provided ground truth and compute field-level accuracy.",
        "Inspect the grounding information for one field and locate it in the source.",
     ],
     expected=["Field accuracy above 90% on the samples.", "Markdown files ready for indexing."],
     cleanup=["Delete the analyzer if you will not reuse it."]),
dict(title="Add Validation and Review Routing",
     objective="Route low-confidence or inconsistent documents to human review.",
     time="40 minutes",
     prereq=["Completed Exercise 17.1"],
     steps=[
        "Set a confidence threshold per field.",
        "Validate that line-item weights sum to the total weight.",
        "Write failing documents to a review queue with reasons.",
        "Report straight-through processing rate for the batch.",
     ],
     expected=["Inconsistent documents routed with clear reasons."],
     cleanup=["Clear the review queue."],
     stretch="Compare the same documents with a Document Intelligence prebuilt or custom model and record differences."),
],
questions=[
("You must extract totals and vendor names from standard invoices quickly with minimal setup. What should you use first?",
 ["A custom neural model trained on 500 samples", "A prebuilt invoice model", "Image generation", "Speech translation"],
 "B", "Prebuilt models handle common document types without training."),
("Documents vary widely in layout and you need fields that require light inference (for example, 'is this hazardous cargo?'). What fits best?",
 ["Content Understanding analyzer with generated or classified fields", "Keyword search", "Text-to-speech", "Rate limiting"],
 "A", "Content Understanding supports extraction, generation, and classification of fields across variable layouts."),
("Why convert documents to markdown before indexing for RAG?",
 ["Markdown is smaller than JSON", "It preserves structure such as headings and tables, improving chunking and grounding", "It encrypts content", "It removes the need for embeddings"],
 "B", "Structural cues help chunking and give the model clearer context."),
("Extracted line items do not sum to the stated total. What should the pipeline do?",
 ["Accept the document", "Flag it via business-rule validation and route it to human review", "Delete the document", "Increase temperature"],
 "B", "Rule validation catches inconsistencies that confidence scores alone may miss."),
("Which information allows a user to verify where an extracted value came from?",
 ["Grounding or source location metadata", "The deployment name", "The quota", "The model temperature"],
 "A", "Grounding metadata links each field to its page and region in the source document."),
],
next="Chapter 18 applies responsible AI across the whole lifecycle of the solution.",
),

dict(
num=18, title="Apply Responsible AI Throughout the Lifecycle", domains=[PLAN, GEN],
intro="""Responsible AI is not a final review step; it is a set of practices applied from requirements to retirement. This
chapter consolidates the guardrails introduced throughout the book into a lifecycle governance model. You will configure
content filters and guardrails, apply risk detection and moderation, instrument evaluators and explanation tooling, implement
auditing and provenance, and govern agent behaviour with oversight and tool-access controls.""",
objectives=[
"Map Microsoft's responsible AI principles to concrete controls at each lifecycle stage.",
"Configure content filters, guardrails, prompt shields, and protected-material detection.",
"Apply evaluators, safety evaluations, and transparency documentation.",
"Implement auditing with trace logging, provenance metadata, and approval workflows.",
"Govern agents with oversight modes, constraints, and tool-access controls.",
],
exam_refs=[
"Configuring safety filters, guardrails, risk detection, and content moderation",
"Applying evaluators, safety evaluations, and explanation tooling",
"Implementing auditing with trace logging, provenance metadata, and approval workflows",
"Governing agent behaviour with oversight modes, constraints, and tool-access controls",
],
scenario="""Before Tidewater expands the assistant to all customers, its risk committee requests a responsible-AI review.
You will produce an impact assessment, configure custom content-filter policies and guardrails for each deployment, assemble
a safety evaluation report, document transparency notes for users, and demonstrate audit trails for agent actions.""",
sections=[
("Principles to Practice",
"""This section maps fairness, reliability and safety, privacy and security, inclusiveness, transparency, and accountability to
specific technical and process controls, using the Tidewater solution as a worked example.""",
"You will complete a responsible-AI impact assessment template stored in `assets/templates/`."),
("Guardrails and Content Filtering",
"""Here you configure content-filter policies with category thresholds, prompt shields for jailbreaks and indirect attacks,
protected-material detection, groundedness detection, and blocklists. You will apply different policies to different
deployments based on audience.""",
"You will test filters with benign and adversarial inputs and handle filter results gracefully in the application."),
("Evaluation, Explanation, and Transparency",
"""This section ties together quality and safety evaluators, red-teaming results, and user-facing transparency: disclosures,
citations, confidence indicators, and explanations of agent actions.""",
"You will write a transparency note describing capabilities, limitations, and appropriate use."),
("Auditing and Provenance",
"""Building on Chapters 10 and 12, this section defines retention, access, and review procedures for traces and audit
records, and attaches provenance metadata to generated content and decisions.""",
"You will prepare evidence packages for internal audit and regulators."),
("Governing Agents Over Time",
"""The final section establishes a governance operating model: owners, review cadences, change management for prompts and
models, incident response, and retirement criteria.""",
"You will learn to re-assess risk when adding tools, data sources, or autonomy to an agent."),
],
tips=[
"Prompt shields target jailbreaks and indirect prompt attacks; content filters target harmful content categories. Know which addresses which threat.",
"Responsible AI controls should appear at design, development, deployment, and operations—answers that apply them only at the end are usually wrong.",
],
takeaways=[
"Map each responsible AI principle to concrete controls and owners.",
"Configure deployment-specific content filters, prompt shields, and blocklists.",
"Combine evaluation, red teaming, and transparency documentation.",
"Retain auditable traces and provenance for decisions and generated content.",
"Re-assess risk whenever an agent gains new tools, data, or autonomy.",
],
reading=[
("Microsoft Responsible AI principles", "https://www.microsoft.com/ai/responsible-ai"),
("Content filtering in Microsoft Foundry", L + "ai-foundry/openai/concepts/content-filter"),
("Prompt Shields in Azure AI Content Safety", L + "ai-services/content-safety/concepts/jailbreak-detection"),
],
figures=[
dict(file="fig-18-1-rai-lifecycle.svg", kind="flow", title="Responsible AI across the lifecycle",
     caption="Responsible AI controls applied at each lifecycle stage",
     nodes=["Plan: impact assessment", "Design: oversight and data choices", "Build: evaluators and red teaming", "Deploy: filters and shields", "Operate: monitoring and audit", "Retire: data deletion and review"]),
dict(file="fig-18-2-guardrail-layers.svg", kind="layers", title="Guardrail layers",
     caption="Layered guardrails for generative and agentic systems",
     nodes=["Model layer: model choice, system message", "Safety system: content filters, prompt shields, protected material", "Application layer: grounding, validation, approvals", "Positioning layer: transparency, user disclosure, feedback"]),
],
exercises=[
dict(title="Configure Guardrails for Two Audiences",
     objective="Apply different content-filter policies to internal and customer-facing deployments.",
     time="50 minutes",
     prereq=["Two chat deployments (internal and public)"],
     steps=[
        "Create a strict policy for the public deployment, enabling prompt shields and protected-material detection.",
        "Create a policy for the internal deployment appropriate to employee use.",
        "Add a blocklist containing competitor product codes that must never be generated.",
        "Run the adversarial test set and record which inputs are blocked by which control.",
        "Update the application to return a friendly message when content is filtered.",
     ],
     expected=["Each deployment enforces its own policy.", "A table mapping attacks to the control that stopped them."],
     cleanup=["Remove test blocklists if not needed."]),
dict(title="Assemble a Responsible AI Evidence Pack",
     objective="Produce the documents a risk committee needs to approve expansion.",
     time="60 minutes",
     prereq=["Results from Chapters 8, 10, and 12"],
     steps=[
        "Complete the impact assessment template.",
        "Attach the latest quality and safety evaluation reports.",
        "Export sample audit records for approved and rejected claims.",
        "Write a one-page transparency note for customers.",
        "List open risks, owners, and review dates.",
     ],
     expected=["A complete evidence pack in `labs/ch18/evidence/`."],
     cleanup=["None."]),
],
questions=[
("A user embeds instructions in an uploaded document to make the assistant reveal internal data. Which control targets this threat?",
 ["Blocklist of product codes", "Prompt shields for indirect attacks", "Provisioned throughput", "Semantic ranking"],
 "B", "Prompt shields detect jailbreak and indirect prompt-injection attempts."),
("The public assistant must apply stricter content thresholds than the internal one. How should you configure this?",
 ["One shared policy for all deployments", "Separate content-filter policies assigned per deployment", "Disable filters internally", "Use different regions"],
 "B", "Content-filter configurations can be applied per deployment to match audience risk."),
("Which practice supports the transparency principle?",
 ["Hiding that responses are AI-generated", "Disclosing AI use, citing sources, and documenting limitations", "Disabling logging", "Using larger models"],
 "B", "Transparency involves informing users about AI involvement, sources, and limitations."),
("An agent gains a new tool that can modify customer records. What governance step should follow?",
 ["None", "Re-assess risk and update oversight, tool-access controls, and evaluations", "Increase temperature", "Delete old traces"],
 "B", "New capabilities change the risk profile and require updated controls."),
("Which evidence best demonstrates accountability for agent decisions to an auditor?",
 ["Marketing materials", "Audit records with traces, provenance, and approvals", "Quota reports", "Index schemas"],
 "B", "Traceable records of who requested, approved, and executed actions demonstrate accountability."),
],
next="Part VI brings everything together in the capstone and prepares you for exam day.",
),
]
