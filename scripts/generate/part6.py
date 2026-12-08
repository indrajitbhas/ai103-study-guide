PLAN = "Plan and manage an Azure AI solution (25–30%)"
GEN = "Implement generative AI and agentic solutions (30–35%)"
CV = "Implement computer vision solutions (10–15%)"
TXT = "Implement text analysis solutions (10–15%)"
EXT = "Implement information extraction solutions (10–15%)"
ALL = [PLAN, GEN, CV, TXT, EXT]
L = "https://learn.microsoft.com/azure/"
STUDY = "https://learn.microsoft.com/credentials/certifications/resources/study-guides/ai-103"

# Practice assessment: 20 original questions weighted roughly by exam domain.
PRACTICE = [
(PLAN, "A healthcare client requires that no API keys exist in any environment and that all traffic stays on private networks. Which combination meets both requirements?",
 ["API keys in Key Vault and public endpoints", "Managed identities with Entra ID authentication, local auth disabled, and private endpoints", "Shared access signatures and IP allow-lists", "Personal access tokens and VPN"], "B",
 "Managed identities remove keys entirely and disabling local auth enforces it; private endpoints keep traffic private."),
(PLAN, "Traffic to a chat deployment is steady at a high baseline 24/7 and needs predictable latency. Which deployment option is most appropriate?",
 ["Global batch", "Provisioned throughput", "Standard with minimal TPM", "Developer tier"], "B",
 "Provisioned throughput offers reserved capacity and predictable latency for steady high-volume workloads."),
(PLAN, "A developer needs to call models in a project but must not change networking or delete resources. Which type of role should be assigned?",
 ["A control-plane Owner role", "A data-plane user role scoped to the project", "Subscription Contributor", "No role"], "B",
 "Data-plane roles allow inference without granting resource-management permissions."),
(PLAN, "Which signal indicates that a search index may be serving stale content?",
 ["Rising model temperature", "Failed or missed indexer runs and an unchanged document count", "Low prompt tokens", "High fluency scores"], "B",
 "Indexer execution history and document counts reveal ingestion problems that lead to stale answers."),
(PLAN, "You must automatically block deployment of a prompt change that lowers groundedness. Where should this control live?",
 ["In the system message", "As an evaluation gate in the CI/CD pipeline", "In the content filter", "In the index schema"], "B",
 "CI/CD evaluation gates prevent regressions from reaching production."),
(PLAN, "An agent that can issue credits must be governed so that credits above a threshold need human sign-off. Which mechanism applies?",
 ["Approval workflow with an oversight mode for high-risk tools", "Higher quota", "Semantic ranking", "Batch processing"], "A",
 "Approval flows enforce human oversight for consequential actions."),
(GEN, "A RAG application returns fluent answers that cite documents not present in the retrieved results. Which two controls address this? (Choose the best option.)",
 ["Raise temperature and top_p", "Groundedness evaluation and citation validation against retrieved IDs", "Larger embedding dimensions and more replicas", "Disable semantic ranking"], "B",
 "Groundedness evaluation detects unsupported content and citation validation rejects fabricated references."),
(GEN, "Users ask conversational follow-ups that retrieval cannot interpret alone. What should you add?",
 ["Query rewriting using conversation history", "More partitions", "A blocklist", "Image captioning"], "A",
 "Rewriting follow-ups into standalone queries restores retrieval context."),
(GEN, "An agent must call an internal REST API described by an OpenAPI specification. What is the most direct integration?",
 ["Paste the API documentation into the system message", "Register the API as an OpenAPI tool for the agent", "Fine-tune the model on the API", "Use speech-to-text"], "B",
 "OpenAPI tools let agents call described endpoints with structured arguments."),
(GEN, "A triage agent should pass complex customs questions to a specialist that then owns the conversation. Which pattern is this?",
 ["Concurrent", "Handoff", "Reflection", "Batch"], "B", "Handoff transfers control to another agent."),
(GEN, "The ticketing system rejects responses because fields are missing or mistyped. What should you implement?",
 ["Structured outputs with a strict JSON schema plus validation", "Higher temperature", "Longer prompts", "Speech synthesis"], "A",
 "Schema-enforced outputs and validation guarantee machine-readable responses."),
(GEN, "Costs rose sharply after a release. Which observability data pinpoints the cause most directly?",
 ["Token usage by prompt version and component from traces", "Search index schema", "Number of resource groups", "Content filter categories"], "A",
 "Token analytics from traces localise which change increased consumption."),
(GEN, "Which evaluator checks whether an agent invoked the right tools with correct parameters?",
 ["Fluency", "Tool-call accuracy", "Similarity", "Coherence"], "B", "Tool-call accuracy targets tool selection and parameter correctness."),
(CV, "A form must accept uploaded images, but some contain text instructing the assistant to approve claims. What should you do?",
 ["Treat OCR text as instructions", "Screen embedded text for prompt injection and treat it as untrusted data", "Increase image detail", "Disable uploads permanently"], "B",
 "Embedded text is an indirect injection vector and must be treated as untrusted."),
(CV, "Marketing wants to change only the sky in a generated banner. Which technique applies?",
 ["Mask-based inpainting", "Text translation", "Batch transcription", "Hybrid search"], "A", "Masks restrict edits to the selected region."),
(CV, "You need consistent extraction of the same visual attributes from thousands of product photos. What should you configure?",
 ["A Content Understanding analyzer with defined fields", "Free-form prompts at high temperature", "A rules engine only", "Speech translation"], "A",
 "Analyzers provide structured, repeatable visual extraction."),
(TXT, "Personal data must be removed from support emails before analytics. Which capability fits?",
 ["PII detection and redaction", "Image generation", "Model router", "Index projections"], "A", "PII detection identifies and redacts personal information."),
(TXT, "Domain terms such as depot names are misrecognised in transcripts. What is the best first step?",
 ["Add a phrase list, then evaluate a custom speech model", "Increase TTS speed", "Use document translation", "Change regions"], "A",
 "Phrase lists quickly improve recognition of known terms; custom speech addresses persistent errors."),
(EXT, "Scanned PDFs are uploaded to the knowledge base but never appear in search results. What is missing?",
 ["OCR in the ingestion pipeline", "A blocklist", "Provisioned throughput", "A larger chat model"], "A", "Image-only PDFs require OCR before their text can be indexed."),
(EXT, "Agents need clean document representations with headings and tables preserved for reasoning. What output should the analyzer produce?",
 ["Markdown with grounding metadata", "Raw images only", "Audio files", "Plain text without structure"], "A",
 "Markdown preserves structure and grounding supports citations."),
]


def practice_md():
    from render import place_answer
    global PRACTICE
    PRACTICE = [(d, s, *place_answer(o, a, (i * 3 + 1) % 4), w) for i, (d, s, o, a, w) in enumerate(PRACTICE)]
    out = ["## 21.6 Practice Assessment (20 Questions)", "",
           "Allow 30 minutes. Answer every question before checking the key. The distribution approximates the published domain weights.", ""]
    for i, (dom, stem, opts, _, _) in enumerate(PRACTICE, 1):
        out += [f"**P{i}.** *({dom.split(' (')[0]})* {stem}", ""]
        out += [f"- {chr(65 + k)}. {o}" for k, o in enumerate(opts)]
        out.append("")
    out += ["### Practice Assessment Answer Key", "", "| # | Answer | Explanation |", "|---|---|---|"]
    for i, (_, _, _, ans, why) in enumerate(PRACTICE, 1):
        out.append(f"| P{i} | {ans} | {why} |")
    out += ["", "### Score Interpretation", "",
            "| Score | Interpretation | Next step |", "|---|---|---|",
            "| 18–20 | Ready | Schedule the exam and complete the Chapter 22 review. |",
            "| 14–17 | Nearly ready | Remediate missed domains using the map in Section 21.5. |",
            "| Below 14 | Not yet ready | Repeat the labs for weak domains and retake in one week. |", ""]
    return "\n".join(out)


CHAPTERS = [
dict(
num=19, title="Complete the Capstone", domains=ALL,
intro="""The capstone brings every part of the book together into a single, working solution. You will extend the Tidewater
assistant into an end-to-end claims and support platform that ingests documents, answers grounded questions, assesses damage
photos, handles voice calls, orchestrates specialised agents with approvals, and is secured, monitored, evaluated, and governed.
The capstone is designed to mirror the integrated scenarios that appear on the exam and to give you a portfolio project you can
show to employers.""",
objectives=[
"Integrate retrieval, agents, vision, text, speech, and document extraction into one solution.",
"Apply security, cost, and responsible-AI controls consistently across components.",
"Deploy the solution through CI/CD with evaluation gates.",
"Demonstrate observability and present an evidence-backed solution review.",
],
exam_refs=["All five skill areas of the AI-103 skills outline, applied together in an integrated scenario"],
scenario="""A customer calls to report a damaged shipment, uploads a photo and a scanned bill of lading, and asks about
compensation. Your system transcribes the call, extracts document fields, assesses the photo, retrieves the relevant policy,
calculates compensation with a rules engine, proposes a claim for supervisor approval, and replies in the customer's language—
while every step is traced, evaluated, and auditable.""",
sections=[
("Capstone Requirements and Acceptance Criteria",
"""This section lists functional and non-functional requirements, including quality thresholds, latency targets, cost limits,
and security controls, with acceptance tests for each.""",
"You will plan the work in milestones that reuse artifacts from earlier chapters."),
("Reference Architecture",
"""Here you review the final architecture: Foundry resource and projects, model deployments, Azure AI Search, Content
Understanding, Speech, Language, Content Safety, agents, workflow orchestration, storage, and monitoring, all behind private
networking with managed identities.""",
"You will update the ADRs from Chapter 1 with decisions made during the book."),
("Build and Integrate",
"""This section guides integration milestone by milestone: ingestion, Policy Copilot, Shipment and Claims agents, vision and
document tools, voice front end, and orchestration.""",
"Each milestone ends with an integration test and a short evaluation."),
("Deploy, Evaluate, and Operate",
"""You will deploy through the CI/CD pipeline, run full quality and safety evaluations, load-test, and confirm dashboards and
alerts.""",
"The section includes a go-live checklist covering security, cost, observability, and responsible AI."),
("Present the Solution",
"""The final section prepares a 10-minute solution review: business problem, architecture, evidence of quality and safety,
cost, and open risks.""",
"This mirrors how real projects are approved and reinforces the reasoning skills needed for scenario questions."),
],
tips=["Integrated scenarios often hide one decisive constraint (residency, latency, approval, cost). Identify it before evaluating answer options."],
takeaways=[
"Real solutions combine multiple AI capabilities with consistent security and governance.",
"Acceptance criteria and evaluation evidence turn a demo into a deliverable.",
"CI/CD, observability, and audit trails are part of the solution, not extras.",
"Explaining decisions clearly is as important as building them.",
],
reading=[
("Baseline Microsoft Foundry chat reference architecture", L + "architecture/ai-ml/architecture/baseline-microsoft-foundry-chat"),
("Azure Well-Architected Framework: AI workloads", L + "well-architected/ai/"),
("AI-103 study guide", STUDY),
],
figures=[
dict(file="fig-19-1-capstone-architecture.svg", kind="hub", title="Capstone architecture",
     caption="The integrated Tidewater claims and support platform",
     nodes=["Orchestrator workflow", "Voice front end (Speech)", "Document extraction (Content Understanding)", "Damage photo analysis", "Policy Copilot (AI Search)", "Claims agent with approval", "Rules engine", "Monitoring and evaluation"]),
dict(file="fig-19-2-capstone-milestones.svg", kind="flow", title="Capstone milestones",
     caption="Capstone delivery milestones",
     nodes=["Ingestion", "Grounded Q&A", "Agents and tools", "Vision and documents", "Voice", "Orchestration", "Deploy and evaluate", "Solution review"]),
],
exercises=[
dict(title="Capstone Milestones 1–4: Core Platform",
     objective="Integrate ingestion, grounded Q&A, agents, and document and vision tools.",
     time="4–6 hours",
     prereq=["Completed labs from Chapters 2–17", "Capstone starter repository in `labs/ch19/`"],
     steps=[
        "Re-run infrastructure deployment for a clean `capstone` environment.",
        "Ingest the full capstone corpus and verify index quality metrics.",
        "Deploy the Policy Copilot and pass its acceptance tests.",
        "Register document extraction and photo analysis as agent tools.",
        "Run the integrated scenario test for a text-only claim.",
     ],
     expected=["All milestone 1–4 acceptance tests pass."],
     cleanup=["Keep resources for milestones 5–8."]),
dict(title="Capstone Milestones 5–8: Voice, Orchestration, and Go-Live",
     objective="Complete the platform and produce the solution review.",
     time="4–6 hours",
     prereq=["Completed Exercise 19.1"],
     steps=[
        "Add the voice front end and multilingual replies.",
        "Implement the orchestrator with approval for high-value claims.",
        "Deploy through CI/CD with evaluation gates.",
        "Run load, quality, and safety tests and capture dashboards.",
        "Prepare and rehearse the 10-minute solution review.",
     ],
     expected=["The end-to-end scenario completes with traces, evaluations, and an audit trail.", "A solution review deck and evidence pack."],
     cleanup=["Delete the capstone resource group when finished: `az group delete --name rg-tidewater-capstone --yes --no-wait`."]),
],
next="Chapter 20 practises the architecture reasoning that scenario questions demand.",
),

dict(
num=20, title="Make Architecture Decisions Under Constraints", domains=ALL,
intro="""Exam scenarios rarely ask what a service does; they ask which design best satisfies a set of constraints. This
chapter trains that reasoning. You will learn a structured method for reading scenarios, identifying decisive constraints, and
eliminating distractors, then apply it to case studies that span all exam domains.""",
objectives=[
"Apply a repeatable method to analyse scenario-based questions.",
"Identify decisive constraints such as residency, latency, cost, security, and oversight.",
"Recognise common distractor patterns and eliminate them confidently.",
"Justify architecture choices with explicit trade-offs.",
],
exam_refs=["Cross-domain reasoning across all AI-103 skill areas"],
scenario="""You will work through six mini case studies—from a multilingual call centre to a regulated document-processing
pipeline—each with conflicting requirements. For each, you will produce a decision, the constraint that drove it, and the
alternatives you rejected.""",
sections=[
("A Method for Scenario Questions",
"""This section introduces the READ method: Requirements (what must be true), Exclusions (what is ruled out), Approach (which
service or pattern), and Defend (why alternatives fail).""",
"You will practise it on short examples before tackling full case studies."),
("Decisive Constraints",
"""Here you catalogue constraints that commonly decide answers: data residency, network isolation, keyless access, latency,
throughput, cost, exactness, human oversight, accessibility, and language coverage.""",
"You will learn the service features and patterns each constraint typically points to."),
("Distractor Patterns",
"""This section analyses common distractors: over-engineered solutions, services that sound right but solve a different
problem, answers that meet functional requirements but break a constraint, and outdated practices such as API keys in code.""",
"You will practise eliminating options quickly to save time."),
("Case Studies",
"The core of the chapter presents six case studies, each followed by a worked decision and discussion.",
"""Topics include model selection under cost limits, RAG under strict security trimming, agent oversight, vision safety,
speech accuracy, and document extraction at scale."""),
],
tips=[
"Underline every 'must', 'minimise', and 'without' in a scenario—they usually define the decisive constraint.",
"When two options both work, the exam usually prefers the one with less operational overhead and stronger security.",
],
takeaways=[
"Use a structured method to read and decide on scenarios.",
"Identify the single decisive constraint before comparing options.",
"Eliminate distractors that over-engineer or violate constraints.",
"Prefer managed, secure, least-effort solutions that meet all requirements.",
],
reading=[
("Azure Architecture Center", L + "architecture/"),
("Azure Well-Architected Framework", L + "well-architected/"),
("AI-103 study guide", STUDY),
],
figures=[
dict(file="fig-20-1-read-method.svg", kind="flow", title="The READ method",
     caption="The READ method for scenario questions",
     nodes=["Requirements", "Exclusions", "Approach", "Defend"]),
dict(file="fig-20-2-decisive-constraints.svg", kind="hub", title="Decisive constraints",
     caption="Constraints that most often decide scenario answers",
     nodes=["Scenario", "Data residency", "Network isolation", "Latency and throughput", "Cost ceiling", "Human oversight", "Exactness", "Accessibility"]),
],
exercises=[
dict(title="Decide Under Constraints",
     objective="Apply the READ method to six case studies and justify each decision.",
     time="90 minutes",
     prereq=["Chapters 1–18"],
     steps=[
        "Read case study A and underline every requirement and exclusion.",
        "Identify the decisive constraint in one sentence.",
        "Choose an approach and list two rejected alternatives with reasons.",
        "Repeat for case studies B–F.",
        "Compare your answers with the worked solutions and note any reasoning gaps.",
     ],
     expected=["Six documented decisions with constraints and rejected alternatives."],
     cleanup=["None."]),
],
questions=[
("A scenario requires grounding on HR documents so that employees only see documents for their department, with minimal custom code. What is the best approach?",
 ["Separate model deployments per department", "Azure AI Search with security filters or document-level access control on retrieval", "Fine-tuning per department", "Content filters"],
 "B", "Security trimming at retrieval ensures the model only receives authorised content."),
("A scenario must minimise cost for 10 million short classification requests per day with acceptable accuracy. Which option is preferred?",
 ["Frontier reasoning model", "Small model or prebuilt classification capability", "Multi-agent workflow", "Image model"],
 "B", "Smaller or prebuilt models meet narrow tasks at much lower cost."),
("Which option is a typical distractor in security-related scenarios?",
 ["Using managed identity", "Storing API keys in application configuration files", "Using private endpoints", "Assigning least-privilege roles"],
 "B", "Embedding keys in configuration contradicts keyless best practice."),
("A scenario requires exact tax calculations within an agent conversation. What should you select?",
 ["Ask the model to calculate", "A deterministic function or rules engine tool", "Increase reasoning effort", "Use translation"],
 "B", "Exact, auditable calculations belong in deterministic code."),
("Two options both satisfy all functional requirements. One requires custom infrastructure; the other is a managed feature. Which does the exam typically prefer?",
 ["The custom infrastructure", "The managed feature with less operational overhead", "Neither", "Whichever is newer"],
 "B", "Managed features that meet requirements reduce operational burden and risk."),
],
next="Chapter 21 measures readiness with a practice assessment and a remediation plan.",
),

dict(
num=21, title="Practice Assessment and Remediation", domains=ALL,
intro="""Practice under realistic conditions reveals what you know and what you only think you know. This chapter explains
the exam format and timing strategy, provides an original 20-question practice assessment weighted by domain, and shows you how
to turn results into a focused remediation plan. It also points you to the official Microsoft practice assessment, which you
should take in addition to the questions here.""",
objectives=[
"Describe the exam format, scoring, and time-management strategies.",
"Complete a domain-weighted practice assessment under timed conditions.",
"Analyse results by domain and build a targeted remediation plan.",
"Use official practice resources and the exam sandbox effectively.",
],
exam_refs=["All AI-103 skill areas, weighted approximately by the published percentages"],
scenario="""You will sit the practice assessment in one 30-minute session, score it, map every miss to a chapter and lab,
and produce a two-week remediation schedule.""",
sections=[
("Exam Format and Logistics",
"""This section summarises what to expect: question types (multiple choice, multiple response, case studies, drag-and-drop
style items), the passing score of 700, accommodations, online versus test-centre delivery, and the exam sandbox.""",
"Because exam details can change, always verify the current information on the official exam page before you book."),
("Time Management and Question Strategy",
"""Here you learn pacing targets, how to flag and return to questions, how to approach case studies, and how to read
multiple-response questions carefully.""",
"You will also learn to manage anxiety and avoid changing correct answers without a clear reason."),
("Using Official Practice Resources",
"""This section explains how to use the official practice assessment on Microsoft Learn and AI Skills Navigator, Learn
modules, and the exam sandbox alongside this book.""",
"You will learn to treat practice scores as diagnostic signals rather than predictions."),
("Taking the Practice Assessment",
"Set a timer for 30 minutes, close notes and documentation, and answer all 20 questions below before checking the key.",
"Record your confidence (high, medium, low) for each answer; low-confidence correct answers also need review."),
("Remediation Planning",
"""After scoring, map each missed or low-confidence question to its domain, chapter, and lab using Appendix A. Prioritise
domains with high exam weight and low scores.""",
"Build a two-week plan that alternates reading, labs, and review questions, and retake practice assessments at the end."),
],
extra=practice_md(),
tips=["Treat low-confidence correct answers as misses during remediation—they indicate fragile knowledge."],
takeaways=[
"Know the exam format, passing score, and logistics before exam day.",
"Pace yourself and use flagging strategically.",
"Combine this book's assessment with the official practice assessment.",
"Remediate by domain weight and confidence, not just raw score.",
],
reading=[
("AI-103 study guide", STUDY),
("Exam sandbox", "https://aka.ms/examdemo"),
("Exam scoring and score reports", "https://learn.microsoft.com/credentials/certifications/exam-scoring-reports"),
],
figures=[
dict(file="fig-21-1-domain-weights.svg", kind="layers", title="AI-103 domain weights",
     caption="Published AI-103 skill-area weights (skills measured as of April 16, 2026)",
     nodes=["Implement generative AI and agentic solutions: 30–35%", "Plan and manage an Azure AI solution: 25–30%", "Implement computer vision solutions: 10–15%", "Implement text analysis solutions: 10–15%", "Implement information extraction solutions: 10–15%"]),
dict(file="fig-21-2-remediation-cycle.svg", kind="flow", title="Remediation cycle",
     caption="The practice–analyse–remediate cycle",
     nodes=["Timed practice", "Score by domain", "Map misses to chapters", "Targeted labs", "Retake and compare"]),
],
exercises=[
dict(title="Build Your Remediation Plan",
     objective="Turn practice results into a focused two-week study plan.",
     time="45 minutes",
     prereq=["Completed practice assessment in Section 21.6", "Appendix A coverage map"],
     steps=[
        "Score your assessment and calculate the percentage correct per domain.",
        "List every missed or low-confidence question with its chapter and lab.",
        "Rank domains by (exam weight × gap) to prioritise.",
        "Schedule daily study blocks for two weeks using `assets/templates/study-plan.md`.",
        "Book the official practice assessment for the end of week two.",
     ],
     expected=["A prioritised, dated two-week remediation plan."],
     cleanup=["None."]),
],
next="Chapter 22 provides a condensed final review for the days before the exam.",
),

dict(
num=22, title="Final Review", domains=ALL,
intro="""This final chapter is a condensed review designed for the last few days before the exam. It summarises the most
important concepts, decision rules, and service distinctions from every domain, followed by an exam-day checklist. Use it to
refresh, not to learn for the first time—if a topic here feels unfamiliar, return to the referenced chapter.""",
objectives=[
"Recall key concepts and decision rules for every exam domain.",
"Distinguish commonly confused services and features.",
"Prepare logistics and mindset for exam day.",
],
exam_refs=["All AI-103 skill areas (summary review)"],
scenario="""There is no build in this chapter. Instead, you will complete a one-page self-check for each domain and the
exam-day checklist.""",
sections=[
("Plan and Manage an Azure AI Solution — Review",
"""Foundry resources hold networking and quotas; projects hold agents, evaluations, and files. Choose deployment types by
residency and workload shape: standard for bursty traffic, provisioned for steady high volume, batch for offline jobs. Use
managed identities, disable keys, apply least-privilege data-plane roles, and isolate networks with private endpoints.""",
"""Monitor quotas, costs, drift, safety events, grounding quality, and index health. Configure content filters, prompt shields,
evaluators, audit trails, and approval workflows, and govern agents with oversight modes and tool-access controls (Chapters 1–4, 18)."""),
("Implement Generative AI and Agentic Solutions — Review",
"""Engineer prompts with clear roles and output contracts; use structured outputs for machine-consumed responses; tune
parameters per task; apply reflection when quality gains justify cost. Build RAG with hybrid retrieval and semantic ranking,
cite sources, and troubleshoot stage by stage. Evaluate groundedness, relevance, and safety, and gate deployments on results.""",
"""Define agents with precise instructions, minimal tool schemas, and boundaries; add approvals and idempotency; orchestrate
multiple agents only when responsibilities differ; route across models; use rules engines for exact logic; and trace
everything (Chapters 5–12)."""),
("Implement Computer Vision Solutions — Review",
"""Use multimodal models for flexible visual reasoning and Content Understanding for structured, repeatable extraction from
images and video. Keep alt text concise with separate extended descriptions. Generate and edit images and videos with
appropriate controls and masks.""",
"Screen visual inputs and outputs, treat embedded text as untrusted, and enforce watermark and brand policies (Chapters 13–14)."),
("Implement Text Analysis Solutions — Review",
"""Choose prebuilt Language features for consistent, low-cost extraction, sentiment, and PII redaction; use LLMs for flexible
or domain-specific tasks. Use Translator with glossaries for consistent terminology and LLM translation for tone.""",
"""For speech, choose real-time or batch transcription, use SSML for synthesis, improve domain accuracy with phrase lists and
custom speech, and measure with WER (Chapters 15–16)."""),
("Implement Information Extraction Solutions — Review",
"""Ingest with OCR and layout extraction, chunk by structure, enrich with skills, embed, and index for hybrid search. Monitor
indexer health. Use prebuilt document models for standard types and Content Understanding analyzers for variable layouts and
markdown output.""",
"Validate extracted data with confidence thresholds and business rules, and route exceptions to human review (Chapters 6, 17)."),
],
extra="""## Commonly Confused Pairs

| Often confused | Key distinction |
|---|---|
| Groundedness vs. relevance | Supported by context vs. addresses the question |
| Content filters vs. prompt shields | Harmful content categories vs. jailbreak and indirect injection attacks |
| Control-plane vs. data-plane roles | Manage resources vs. use models and data |
| Agent vs. workflow | Dynamic tool selection vs. fixed, auditable sequence |
| Standard vs. provisioned vs. batch | Bursty pay-per-token vs. reserved steady capacity vs. discounted offline |
| Prebuilt Language vs. LLM extraction | Consistent and cheap vs. flexible and contextual |
| Translator vs. LLM translation | Glossary consistency at scale vs. tone and context adaptation |
| Multimodal chat vs. Content Understanding | Flexible reasoning vs. structured repeatable extraction |

## Exam-Day Checklist

- [ ] Confirm the exam appointment, time zone, and identification requirements.
- [ ] For online delivery, run the system test and prepare a clean, quiet room.
- [ ] Review the decision rules in this chapter—nothing new.
- [ ] Sleep well; arrive or log in early.
- [ ] Read every scenario for its decisive constraint; flag and return rather than stall.
- [ ] Review flagged questions only if time remains, and change answers only with a clear reason.
""",
tips=["Read the last sentence of a scenario question first to know what is being asked, then read the scenario for constraints."],
takeaways=[
"Review decision rules, not raw facts, in the final days.",
"Know the commonly confused pairs cold.",
"Prepare logistics in advance to protect your focus on exam day.",
"After passing, renew annually through the free online renewal assessment.",
],
reading=[
("AI-103 study guide", STUDY),
("Certification renewal", "https://learn.microsoft.com/credentials/certifications/renew-your-microsoft-certification"),
("Microsoft Learn", "https://learn.microsoft.com/training/"),
],
figures=[
dict(file="fig-22-1-domain-summary.svg", kind="hub", title="Final review map",
     caption="The five AI-103 skill areas and their core themes",
     nodes=["AI-103", "Plan and manage: security, cost, RAI", "Generative and agents: RAG, tools, orchestration", "Vision: understand, generate, safeguard", "Text and speech: analyse, translate, voice", "Extraction: ingest, index, documents"]),
],
next="Continue to the back matter for the exam coverage map, glossary, and resources. Good luck on your exam!",
),
]
