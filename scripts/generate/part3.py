PLAN = "Plan and manage an Azure AI solution (25–30%)"
GEN = "Implement generative AI and agentic solutions (30–35%)"
L = "https://learn.microsoft.com/azure/"

CHAPTERS = [
dict(
num=9, title="Give an Agent a Role, Tools, and Boundaries", domains=[GEN, PLAN],
intro="""An agent is a model that can decide which actions to take to reach a goal. That autonomy is powerful and risky in
equal measure. This chapter shows you how to build a well-behaved agent with Foundry Agent Service: define its role and goals,
choose a conversation-tracking approach, design tool schemas, integrate retrieval and custom functions, and set boundaries so
the agent stays within its intended scope.""",
objectives=[
"Define an agent's role, goals, instructions, and scope boundaries.",
"Choose a conversation-tracking and memory approach for multi-turn interactions.",
"Design clear, minimal tool schemas for function calling.",
"Integrate built-in tools (search, code interpreter, file search) and custom functions into an agent.",
"Constrain agent behaviour with tool-access controls and refusal rules.",
],
exam_refs=[
"Defining agent roles, goals, conversation tracking, and tool schemas",
"Building agents that integrate retrieval, function calling, and conversation memory",
"Integrating agent tools, including APIs, knowledge stores, search, content understanding, and custom functions",
"Choosing memory, tool, and knowledge integration services for agents",
],
scenario="""You will build "Tidewater Shipment Agent," which helps customers track shipments, explains delivery policies
using the knowledge index, and opens damage claims. It has three tools: `get_shipment_status` (read-only API),
`search_policies` (Azure AI Search), and `open_claim` (write action). By the end of the chapter, the agent can hold a
multi-turn conversation, call the right tool with valid arguments, and refuse out-of-scope requests.""",
sections=[
("What Makes an Agent Different",
"""This section contrasts single-call applications, deterministic workflows, and agents. You will learn the agent loop—
reason, select tool, act, observe—and the components Foundry Agent Service manages: agents, conversations or threads, runs,
messages, and tool calls.""",
"""We discuss when an agent is the right choice and when a predefined workflow is safer and cheaper, a distinction the exam
probes through scenario questions."""),
("Role, Goals, and Instructions",
"""Agent instructions function like a job description. This section writes instructions that state purpose, audience,
allowed actions, prohibited actions, escalation rules, and tone, then tests them against off-topic and adversarial inputs.""",
"""You will learn to keep instructions concise and to move volatile facts into knowledge sources rather than embedding them
in instructions."""),
("Conversation State and Memory",
"""This section explains server-managed conversation history, client-managed history, summarisation of long conversations, and
long-term memory that persists user preferences across sessions.""",
"""You will weigh privacy, cost, and accuracy trade-offs and implement retention policies that delete conversation data when it
is no longer needed."""),
("Design and Integrate Tools",
"""Tools are described to the model by name, description, and JSON schema. This section shows how to write schemas that are
unambiguous, minimise optional parameters, and validate arguments before execution.""",
"""You will integrate built-in tools such as file search, Azure AI Search, code interpreter, and OpenAPI-defined APIs, as well
as custom Python functions, and compare their security and operational characteristics. Model Context Protocol (MCP) servers
are introduced as a standard way to expose tools."""),
("Boundaries and Tool-Access Controls",
"""Boundaries keep agents safe. This section limits the tool set per agent, applies per-tool identities and allow-lists,
caps iterations, and requires confirmation before write actions.""",
"""You will also handle tool errors gracefully so the agent explains failures rather than retrying endlessly or inventing
results."""),
],
tips=[
"If a scenario needs a fixed, auditable sequence of steps, a workflow is usually preferable to a free-form agent.",
"Tool descriptions matter: vague names and descriptions are a common reason agents call the wrong tool.",
],
takeaways=[
"Agents loop through reasoning, tool selection, action, and observation.",
"Instructions define role, scope, allowed actions, and escalation rules.",
"Choose conversation and memory strategies with privacy and cost in mind.",
"Clear, minimal tool schemas with server-side validation drive reliable function calling.",
"Restrict tools per agent and require confirmation for consequential actions.",
],
reading=[
("Foundry Agent Service overview", L + "ai-foundry/agents/overview"),
("Function calling", L + "ai-foundry/openai/how-to/function-calling"),
("Tools for Foundry agents", L + "ai-foundry/agents/how-to/tools/overview"),
],
figures=[
dict(file="fig-09-1-agent-loop.svg", kind="flow", title="The agent loop",
     caption="The reason–act–observe loop of a tool-using agent",
     nodes=["User message", "Reason about goal", "Select tool", "Validate arguments", "Execute tool", "Observe result", "Respond or continue"]),
dict(file="fig-09-2-agent-tools.svg", kind="hub", title="Shipment Agent tools",
     caption="The Tidewater Shipment Agent and its tools",
     nodes=["Shipment Agent", "get_shipment_status (read)", "search_policies (AI Search)", "open_claim (write, confirm)", "Conversation memory", "Instructions and boundaries"]),
],
exercises=[
dict(title="Create the Shipment Agent",
     objective="Create an agent with instructions, a knowledge tool, and a custom function.",
     time="60 minutes",
     prereq=["Foundry project with chat deployment", "Knowledge index from Chapter 6", "`azure-ai-projects` and `azure-identity` installed"],
     steps=[
        "Write agent instructions in `labs/ch09/instructions.md` covering purpose, allowed actions, prohibited actions, and escalation.",
        "Define the `get_shipment_status` function with a JSON schema that requires a tracking number matching `^TW[0-9]{8}$`.",
        "Connect the Azure AI Search index as a knowledge tool.",
        "Create the agent in your project using the Foundry SDK, referencing your chat deployment by name.",
        "Start a conversation, ask for a shipment status, and confirm the tool call and its arguments in the run details.",
        "Ask an out-of-scope question (for example, stock tips) and confirm a polite refusal.",
     ],
     expected=["The agent calls the correct tool with valid arguments.", "Out-of-scope requests are refused according to instructions."],
     cleanup=["Delete test conversations; keep the agent for Chapter 10."]),
dict(title="Validate Tool Arguments and Handle Errors",
     objective="Protect a write tool with validation and graceful error handling.",
     time="40 minutes",
     prereq=["Completed Exercise 9.1"],
     steps=[
        "Add an `open_claim` function that requires tracking number, damage category (enum), and description.",
        "Validate arguments server-side with Pydantic before executing.",
        "Return structured errors (not exceptions) to the agent when validation fails.",
        "Test with a malformed tracking number and confirm the agent asks the user for a correction.",
        "Set a maximum number of tool calls per run.",
     ],
     expected=["Invalid arguments never reach the backend.", "The agent recovers by asking clarifying questions."],
     cleanup=["None."]),
],
questions=[
("A process must always execute five steps in the same order with full auditability. Which approach is most suitable?",
 ["A free-form autonomous agent", "A deterministic workflow, optionally calling models within steps", "A single prompt with all steps", "A multi-agent debate"],
 "B", "Fixed, auditable sequences are best implemented as workflows; agents suit open-ended tasks that require dynamic tool selection."),
("An agent frequently calls `search_policies` when it should call `get_shipment_status`. What should you improve first?",
 ["Model temperature", "Tool names, descriptions, and parameter schemas", "Search index replicas", "Budget alerts"],
 "B", "The model selects tools from their descriptions and schemas; ambiguity there causes wrong selections."),
("Where should frequently changing policy details be placed?",
 ["In the agent instructions", "In a knowledge source the agent retrieves from", "In the tool name", "In the deployment name"],
 "B", "Knowledge sources can be updated without editing instructions and keep instructions concise."),
("Why validate tool arguments on the server even when a JSON schema is supplied to the model?",
 ["Schemas are ignored by models", "Model output is untrusted input and may still contain invalid or malicious values", "Validation reduces token cost", "It is required for streaming"],
 "B", "Defence in depth requires treating model-generated arguments as untrusted before executing actions."),
("Which control most directly prevents an agent from looping indefinitely between tools?",
 ["A maximum tool-call or iteration limit per run", "A larger model", "Semantic ranking", "Private endpoints"],
 "A", "Iteration limits bound execution and cost and force the agent to respond or escalate."),
],
next="Chapter 10 adds human approval and reliable execution to the agent's consequential actions.",
),

dict(
num=10, title="Add Approvals and Reliable Execution", domains=[GEN, PLAN],
intro="""Autonomy without oversight is a liability. This chapter adds human-in-the-loop approvals, oversight modes, and
reliability patterns to the Shipment Agent. You will design semiautonomous workflows in which the agent proposes and a person
approves, implement idempotent and resumable actions, and record an audit trail that links every action to its trigger,
approver, and evidence.""",
objectives=[
"Choose an oversight mode—fully autonomous, semiautonomous, or human-led—based on risk.",
"Implement approval steps that pause execution and resume after a human decision.",
"Make agent actions idempotent, retryable, and resumable after failures.",
"Record provenance and audit logs for every consequential action.",
],
exam_refs=[
"Building autonomous or semiautonomous workflows with safeguards and approval flow controls",
"Implementing auditing through trace logging, provenance metadata, and approval workflows",
"Governing agent behaviour with oversight modes, constraints, and tool-access controls",
],
scenario="""Tidewater policy says claims above €500 require a supervisor's approval. You will modify the `open_claim` flow
so that the agent prepares the claim, a supervisor approves or rejects it through a simple review queue, and the agent
completes or cancels the action. You will also make the claim submission idempotent so that network retries never create
duplicate claims.""",
sections=[
("Risk-Based Oversight Modes",
"""This section introduces a risk matrix that classifies actions by reversibility, financial impact, and data sensitivity, and
maps each class to an oversight mode. Low-risk reads run autonomously; high-risk writes require approval.""",
"You will document oversight decisions per tool and see how they relate to responsible-AI accountability principles."),
("Implement Approval Workflows",
"""Here you implement a pause-and-resume pattern: the agent emits a proposed action, the workflow stores it with full context,
notifies an approver, and resumes on decision. You will compare implementing this in agent workflows, in Durable Functions,
and in Logic Apps.""",
"""The section covers approval timeouts, escalation, and how to present proposed actions to approvers clearly enough for an
informed decision."""),
("Reliable Execution Patterns",
"""Distributed systems fail. This section applies idempotency keys, retries with backoff, compensation steps, and checkpointing
so that long-running agent tasks survive restarts and partial failures.""",
"""You will learn the difference between at-least-once and exactly-once semantics and how to design tools that tolerate
duplicate calls."""),
("Provenance, Audit, and Accountability",
"""Every consequential action should answer: who asked, what the agent saw, which tool it called with what arguments, who
approved, and what happened. This section designs an audit record and stores it alongside traces.""",
"""You will attach provenance metadata—source documents, model version, prompt version—to outputs so decisions can be
reconstructed later."""),
],
tips=[
"High-impact, irreversible actions in a scenario call for human approval; look for answers that pause execution rather than log after the fact.",
"Idempotency keys are the standard answer to 'retries create duplicate records'.",
],
takeaways=[
"Match oversight to risk: autonomous for safe reads, approval for consequential writes.",
"Approval workflows pause, persist context, notify, and resume on decision.",
"Idempotency and checkpointing make agent actions safe to retry.",
"Audit records link requester, evidence, tool call, approver, and outcome.",
],
reading=[
("Durable Functions human interaction pattern", L + "azure-functions/durable/durable-functions-overview"),
("Responsible AI practices for Microsoft Foundry", L + "ai-foundry/responsible-use-of-ai-overview"),
("Foundry Agent Service: workflows", L + "ai-foundry/agents/concepts/workflow"),
],
figures=[
dict(file="fig-10-1-approval-flow.svg", kind="flow", title="Human-in-the-loop approval",
     caption="A semiautonomous claim flow with supervisor approval",
     nodes=["Agent drafts claim", "Risk check (> €500?)", "Persist proposal", "Notify supervisor", "Approve or reject", "Resume and execute", "Write audit record"]),
dict(file="fig-10-2-oversight-modes.svg", kind="layers", title="Oversight modes by risk",
     caption="Oversight modes mapped to action risk",
     nodes=["Read-only lookups: autonomous", "Reversible low-value writes: autonomous with notification", "Financial or customer-impacting writes: approval required", "Irreversible or regulated actions: human-led, agent assists"]),
],
exercises=[
dict(title="Add a Supervisor Approval Step",
     objective="Pause high-value claims for approval and resume on decision.",
     time="60 minutes",
     prereq=["Shipment Agent from Chapter 9", "Azure Storage table or Cosmos DB for proposals"],
     steps=[
        "Modify `open_claim` to return a `pending_approval` status when the amount exceeds €500.",
        "Persist the proposal with conversation ID, arguments, evidence, and a unique proposal ID.",
        "Build a minimal review CLI (`labs/ch10/review.py`) that lists, approves, or rejects proposals.",
        "On approval, execute the claim and post the outcome back into the conversation.",
        "Test a €200 claim (autonomous) and a €900 claim (approval required).",
     ],
     expected=["Low-value claims complete immediately; high-value claims wait for approval.", "The customer is informed of the pending status."],
     cleanup=["Clear the proposals table."]),
dict(title="Make Claim Submission Idempotent",
     objective="Ensure retries never create duplicate claims.",
     time="30 minutes",
     prereq=["Completed Exercise 10.1"],
     steps=[
        "Generate an idempotency key from conversation ID and proposal ID.",
        "Store processed keys and return the original result for duplicates.",
        "Simulate a timeout after submission and retry three times.",
        "Confirm exactly one claim exists and the audit log shows three attempts.",
     ],
     expected=["Exactly one claim created despite retries."],
     cleanup=["Delete test claims."]),
],
questions=[
("An agent can issue refunds. Company policy requires a manager to authorise refunds above a threshold. What should you implement?",
 ["Post-hoc logging only", "An approval step that pauses execution until a manager decides", "A higher temperature", "Removing the refund tool entirely"],
 "B", "A human-in-the-loop approval enforces the policy before the action executes while preserving agent assistance."),
("Network retries are creating duplicate shipment orders. What is the standard fix?",
 ["Disable retries", "Use idempotency keys so repeated calls return the original result", "Increase quota", "Use a larger model"],
 "B", "Idempotency keys make operations safe to repeat under at-least-once delivery."),
("Which information is essential in an audit record for an agent action?",
 ["Only the final answer", "Requester, inputs and evidence, tool and arguments, approver, outcome, and versions", "The model's temperature only", "The Azure region"],
 "B", "A complete audit trail allows the decision to be reconstructed and accountability assigned."),
("Which oversight mode fits a read-only shipment status lookup?",
 ["Human-led", "Approval required", "Autonomous", "Disabled"],
 "C", "Read-only, low-risk actions can safely run autonomously."),
("An approval request has been pending for 48 hours. What should a well-designed workflow do?",
 ["Approve automatically", "Escalate or time out according to a defined policy and inform the user", "Delete the conversation", "Retry the model call"],
 "B", "Timeouts and escalation paths are part of robust approval design; silent auto-approval defeats oversight."),
],
next="Chapter 11 coordinates several specialised agents and models to handle more complex work.",
),

dict(
num=11, title="Orchestrate Multiple Agents and Models", domains=[GEN],
intro="""As requirements grow, a single agent with many tools becomes hard to steer and test. This chapter introduces
orchestration: splitting work among specialised agents, routing requests to the right model, and combining LLMs with rules
engines. You will compare orchestration patterns—sequential, concurrent, handoff, group chat, and planner-executor—and learn
how to choose among them without creating an unmanageable system.""",
objectives=[
"Compare multi-agent orchestration patterns and choose one for a scenario.",
"Implement connected agents and handoffs using Foundry Agent Service and Microsoft Agent Framework.",
"Route requests across models by complexity, cost, and modality.",
"Combine LLM reasoning with deterministic rules engines in hybrid flows.",
],
exam_refs=[
"Implementing orchestrated multi-agent solutions",
"Orchestrating multiple models, flows, or hybrid LLM and rules engines",
"Designing workflows, tool-augmented flows, and multistep reasoning pipelines",
],
scenario="""Tidewater's assistant now covers support, claims, and customs documentation. You will split it into a triage
agent that routes requests, a claims agent with approval controls, a customs agent that reads trade documents, and a rules
engine that calculates compensation exactly. A model router sends simple questions to a small model and complex ones to a
reasoning model.""",
sections=[
("When to Use Multiple Agents",
"""This section explains the benefits—separation of concerns, focused instructions, independent testing—and the costs—latency,
token overhead, and debugging complexity—of multi-agent systems.""",
"You will apply a simple test: split only when responsibilities, tools, or permissions differ meaningfully."),
("Orchestration Patterns",
"""Here you study sequential pipelines, concurrent fan-out/fan-in, handoff, group chat with a moderator, and planner-executor
(magentic) patterns, each illustrated with a Tidewater example.""",
"You will learn how each pattern handles shared state, failures, and termination conditions."),
("Implement Connected Agents and Workflows",
"""This section implements a triage agent that delegates to specialised agents as tools, then re-implements the flow as an
explicit workflow using Microsoft Agent Framework.""",
"You will compare developer experience, observability, and control between the two approaches."),
("Model Routing and Hybrid LLM–Rules Flows",
"""Not every request needs your most capable model. This section builds a router that classifies requests and selects a
model, and evaluates the cost and quality impact. The Foundry model router is presented as a managed alternative.""",
"""You will also move exact computations—compensation amounts, tariff lookups—into a rules engine called as a tool, keeping
the LLM for language understanding."""),
],
tips=[
"If calculations must be exact and auditable, expect the correct answer to delegate them to deterministic code or a rules engine.",
"More agents is not automatically better; choose the simplest pattern that meets the requirement.",
],
takeaways=[
"Split into multiple agents only when responsibilities, tools, or permissions differ.",
"Choose orchestration patterns based on dependency structure, parallelism, and control needs.",
"Connected agents are quick to build; explicit workflows give more control and observability.",
"Route requests to the cheapest model that meets quality requirements.",
"Use rules engines for exact logic and LLMs for language understanding.",
],
reading=[
("Connected agents in Foundry Agent Service", L + "ai-foundry/agents/how-to/connected-agents"),
("Microsoft Agent Framework overview", "https://learn.microsoft.com/agent-framework/overview/agent-framework-overview"),
("Model router for Microsoft Foundry", L + "ai-foundry/openai/concepts/model-router"),
],
figures=[
dict(file="fig-11-1-multi-agent-topology.svg", kind="hub", title="Tidewater multi-agent topology",
     caption="A triage agent coordinating specialised agents and a rules engine",
     nodes=["Triage agent", "Support agent", "Claims agent (approval)", "Customs agent", "Compensation rules engine", "Model router"]),
dict(file="fig-11-2-orchestration-patterns.svg", kind="layers", title="Orchestration patterns",
     caption="Common multi-agent orchestration patterns",
     nodes=["Sequential: A, then B, then C", "Concurrent: fan-out, then aggregate", "Handoff: transfer control to a specialist", "Group chat: moderated collaboration", "Planner–executor: plan, delegate, verify"]),
],
exercises=[
dict(title="Build a Triage Agent with Connected Specialists",
     objective="Route requests from a triage agent to specialised agents.",
     time="70 minutes",
     prereq=["Shipment and claims agents from Chapters 9–10"],
     steps=[
        "Create a customs agent with access to a sample trade-document index.",
        "Create a triage agent whose instructions describe when to delegate to each specialist.",
        "Register the specialists as connected agents (tools) of the triage agent.",
        "Test ten mixed requests and record which specialist handled each.",
        "Inspect traces to see delegation calls and token usage per agent.",
     ],
     expected=["At least nine of ten requests routed to the correct specialist."],
     cleanup=["Delete test conversations."]),
dict(title="Add a Model Router and a Rules Engine",
     objective="Reduce cost with routing and guarantee exact compensation calculations.",
     time="45 minutes",
     prereq=["Completed Exercise 11.1", "A small model deployment and a reasoning model deployment"],
     steps=[
        "Implement a classifier that labels requests as simple or complex.",
        "Route simple requests to the small model and complex ones to the reasoning model.",
        "Implement `calculate_compensation` as a Python rules function and expose it as a tool.",
        "Compare cost and quality on the Chapter 8 dataset with and without routing.",
     ],
     expected=["Lower average cost per request with no significant quality loss.", "Compensation amounts computed exactly by code."],
     cleanup=["Delete the extra deployments if no longer needed."]),
],
questions=[
("Three independent analyses must run on the same document and their results combined. Which pattern fits?",
 ["Sequential", "Concurrent fan-out/fan-in", "Handoff", "Single agent with no tools"],
 "B", "Independent tasks can run in parallel and be aggregated, reducing latency."),
("Compensation must be calculated exactly according to a published tariff. What is the best design?",
 ["Ask the LLM to compute it", "Call a deterministic rules engine or function as a tool", "Use image generation", "Use a higher temperature"],
 "B", "Deterministic code guarantees exact, auditable results; the LLM gathers inputs and explains outcomes."),
("What is a primary drawback of adding more agents to a solution?",
 ["Lower security", "Increased latency, token overhead, and debugging complexity", "No support for tools", "Inability to use RAG"],
 "B", "Each additional agent adds calls and coordination, increasing cost and complexity."),
("How can a solution reduce cost when most user questions are simple?",
 ["Send everything to the largest reasoning model", "Route simple requests to a smaller model and complex ones to a larger model", "Disable caching", "Increase max tokens"],
 "B", "Model routing matches request complexity to model capability and cost."),
("A support agent must transfer a conversation to a billing specialist agent, which then owns the conversation. Which pattern is this?",
 ["Handoff", "Fan-out", "Batch", "Reflection"],
 "A", "Handoff transfers control of the interaction to another agent."),
],
next="Chapter 12 makes the deployed agents observable so you can diagnose and improve them in production.",
),

dict(
num=12, title="Observe and Diagnose Deployed Agents", domains=[GEN, PLAN],
intro="""Once agents reach production, you need to see what they are doing and why. This chapter sets up observability
with OpenTelemetry tracing, Application Insights, and Foundry monitoring. You will analyse token usage and latency, track
safety signals and quality drift, evaluate agent behaviour with agent-specific evaluators, and perform structured error
analysis on real conversations.""",
objectives=[
"Instrument applications and agents with OpenTelemetry tracing.",
"Analyse token usage, latency breakdowns, and cost per conversation.",
"Monitor safety events, quality drift, and grounding quality in production.",
"Evaluate agent behaviour with intent resolution, tool-call accuracy, and task adherence evaluators.",
"Perform error analysis and feed findings back into development.",
],
exam_refs=[
"Setting up observability with tracing, token analytics, safety signals, and latency breakdowns",
"Integrating monitoring into deployed agents, evaluating agent behaviour, and performing error analysis",
"Monitoring model performance, drift, safety events, and grounding quality",
],
scenario="""Two weeks after launch, Tidewater sees rising costs and a few complaints about wrong claim categories. You will
use traces to find a tool-selection bug, a token-heavy prompt, and a drift in groundedness after a policy update, then build a
monitoring dashboard with alerts so the team spots such issues within hours instead of weeks.""",
sections=[
("Tracing Fundamentals",
"""This section explains spans, traces, attributes, and the OpenTelemetry semantic conventions for generative AI. You will
enable tracing for the Foundry SDK and agent runs and view traces in the Foundry portal and Application Insights.""",
"We discuss what to capture—and what not to capture—given privacy requirements, including options to omit message content."),
("Token Analytics and Latency Breakdown",
"""Here you break down latency by stage—retrieval, model time-to-first-token, tool execution—and tokens by agent, tool, and
prompt version.""",
"You will build KQL queries and workbooks that show cost per conversation and identify expensive outliers."),
("Monitoring Quality, Safety, and Drift",
"""This section configures continuous evaluation on sampled production traffic, tracks safety filter triggers, and detects
drift in groundedness or relevance after content or model changes.""",
"You will set alert rules and define who responds to each alert."),
("Evaluate Agent Behaviour",
"""Agents need more than answer-quality metrics. This section uses agent evaluators for intent resolution, tool-call accuracy,
and task adherence, applied to traced conversations.""",
"You will compare agent versions using the same conversation set."),
("Error Analysis in Practice",
"""The final section turns observations into improvements: sample failing conversations, categorise root causes, quantify
impact, and prioritise fixes.""",
"You will create a weekly review ritual and a template for recording findings."),
],
tips=[
"For 'which step is slow' questions, look for distributed tracing with per-span latency rather than aggregate metrics.",
"Agent-specific evaluators (tool-call accuracy, intent resolution, task adherence) assess behaviour that answer-quality metrics miss.",
],
takeaways=[
"OpenTelemetry tracing reveals each step of an agent run.",
"Token and latency breakdowns locate cost and performance problems precisely.",
"Continuous evaluation on sampled traffic detects quality and safety drift.",
"Agent evaluators measure tool use and task completion, not just answer text.",
"Regular error analysis converts observations into prioritised fixes.",
],
reading=[
("Trace your application with Microsoft Foundry", L + "ai-foundry/how-to/develop/trace-application"),
("Azure Monitor OpenTelemetry overview", L + "azure-monitor/app/opentelemetry-overview"),
("Agent evaluators", L + "ai-foundry/concepts/evaluation-evaluators/agent-evaluators"),
],
figures=[
dict(file="fig-12-1-observability-stack.svg", kind="layers", title="Observability stack",
     caption="Layers of observability for deployed agents",
     nodes=["Instrumentation: OpenTelemetry spans and GenAI attributes", "Collection: Application Insights / Azure Monitor", "Analysis: Foundry tracing views, KQL, workbooks", "Evaluation: continuous quality, safety, agent evaluators", "Action: alerts, error analysis, fixes"]),
dict(file="fig-12-2-trace-anatomy.svg", kind="flow", title="Anatomy of an agent trace",
     caption="Spans recorded for a single agent run",
     nodes=["Request span", "Agent run span", "Model call span", "Tool call span", "Retrieval span", "Response span"]),
],
exercises=[
dict(title="Instrument and Explore Traces",
     objective="Enable tracing and locate a slow step and an expensive prompt.",
     time="50 minutes",
     prereq=["Application Insights connected to the Foundry project", "`azure-monitor-opentelemetry` installed"],
     steps=[
        "Enable OpenTelemetry tracing in the Policy Copilot and Shipment Agent.",
        "Run the Chapter 8 dataset through the agent to generate traces.",
        "Find the slowest span type and the most token-intensive request.",
        "Write a KQL query that reports tokens per conversation by agent.",
        "Pin the query results to a workbook.",
     ],
     expected=["Traces visible in the Foundry portal and Application Insights.", "A workbook showing tokens and latency per conversation."],
     cleanup=["Reduce sampling or disable content capture if not needed."]),
dict(title="Evaluate Agent Behaviour and Set Alerts",
     objective="Score agent runs with agent evaluators and alert on drift.",
     time="45 minutes",
     prereq=["Completed Exercise 12.1"],
     steps=[
        "Run intent resolution, tool-call accuracy, and task adherence evaluators on 20 traced conversations.",
        "Identify the conversation category with the lowest tool-call accuracy and inspect its traces.",
        "Fix the root cause (for example, an ambiguous tool description) and re-evaluate.",
        "Create an alert when groundedness on sampled traffic drops below your threshold.",
     ],
     expected=["Improved tool-call accuracy after the fix.", "An active alert rule for quality drift."],
     cleanup=["Disable alert rules in non-production environments when finished."]),
],
questions=[
("Users report slow responses. Which capability shows exactly which step of the agent run is slow?",
 ["Budget alerts", "Distributed tracing with per-span latency", "Content filters", "Semantic ranking"],
 "B", "Tracing records spans for each step, revealing where time is spent."),
("Groundedness scores drop after a policy document update. What monitoring practice detects this quickly?",
 ["Continuous evaluation on sampled production traffic with alerts", "Annual manual review", "Increasing quota", "Disabling tracing"],
 "A", "Continuous evaluation surfaces quality drift soon after it occurs."),
("Which evaluator assesses whether an agent invoked the correct tools with correct parameters?",
 ["Fluency", "Tool-call accuracy", "BLEU", "Coherence"],
 "B", "Tool-call accuracy evaluates the appropriateness and correctness of tool invocations."),
("Privacy rules prohibit storing customer message text in logs. How should tracing be configured?",
 ["Disable all tracing", "Keep tracing but disable or redact message content capture", "Store messages in a public blob", "Log only to the console"],
 "B", "Tracing can retain structure, timings, and token counts while omitting or redacting content."),
("Costs doubled after a release. What is the most direct way to find the cause?",
 ["Analyse token usage per prompt version and agent from traces", "Change regions", "Rebuild the search index", "Lower temperature"],
 "A", "Token analytics by version and component pinpoints which change increased consumption."),
],
next="Part IV turns to images, video, text, and speech, beginning with visual understanding in Chapter 13.",
),
]
