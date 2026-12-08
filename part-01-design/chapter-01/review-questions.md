# Chapter 1 Review Questions: From Business Requirement to AI Architecture

> **Last updated:** December 2026 · Skills baseline: April 16, 2026 · Questions are original, written by the author, and are
> not taken from any exam.

Answer each question before you check the answer key at the end of this file. If you miss a question, or get it right by
guessing, go back to the section listed in its explanation.

### Question 1.1

Tidewater Logistics must sort about 200,000 short shipment notes a day into one of eight fixed categories. Each result must
come back in under a second, and the pilot budget is tight. The team has already shown that the categories can be predicted
from the note text alone. Which option should you evaluate first?

- **A.** A frontier reasoning model with a detailed system prompt that explains each category
- **B.** A small language model (SLM), or a custom classification capability, deployed for this single task
- **C.** A multi-agent workflow in which a planner agent hands each note to a specialist agent
- **D.** An image generation model that turns each note into a visual summary before classification

### Question 1.2

Tidewater has two teams. One builds the customer support assistant, and the other builds a claims-extraction pipeline. Each
team needs its own models, agents, and knowledge connections, with separate access control. Security wants networking,
governance, and billing managed in one place with as little administration as possible. What should you create?

- **A.** Two separate Azure tenants, one per team
- **B.** One Foundry project shared by both teams, with naming conventions to tell their assets apart
- **C.** Two classic hub-based projects, each with its own hub resource
- **D.** One Foundry resource that contains two Foundry projects, one per team

### Question 1.3

Damage claims arrive as packets that combine a scanned claim form, several photos of the damaged goods, and a short voice
note from the driver. The business wants one structured JSON record per claim, with fields grounded in the source content.
Which Foundry Tool fits best?

- **A.** Azure Content Understanding
- **B.** Azure Document Intelligence with the prebuilt invoice model only
- **C.** Azure Translator
- **D.** Azure Language sentiment analysis

### Question 1.4

During testing, the Tidewater chat agent sometimes offers refunds of USD 900 when customers insist. Company policy says that
refunds over USD 500 need human approval. Which design change best reflects the responsible AI principle of
**accountability**?

- **A.** Increase the model temperature so the agent gives more varied answers
- **B.** Add more refund examples to the system prompt and trust the model to follow them
- **C.** Route refund requests over USD 500 to a human approver through a deterministic rule, and log every decision
- **D.** Remove the refund topic from the model card

### Question 1.5

Tidewater's legal team requires that AI inference for EU customers is processed inside the EU. Chat traffic is bursty and
unpredictable, and the team wants to pay per token rather than reserve capacity. Which deployment type should you choose for
the chat model?

- **A.** Global Standard
- **B.** Data Zone Standard (EU)
- **C.** Global Batch
- **D.** Global provisioned throughput

---

## Answer Key and Explanations

**1.1 — Correct answer: B.** The task is narrow, high-volume, and latency-sensitive, and the categories are fixed. An SLM or
a custom classifier can usually meet the quality bar at much lower cost and latency. This follows the rule from Section
1.4: choose the smallest or most specialised option that meets the quality bar.

- **A** is wrong because reasoning models spend extra compute on multi-step problems. That increases latency and cost
  with no benefit for single-label classification.
- **C** is wrong because a multi-agent design adds orchestration overhead, more model calls, and more failure points for a
  task that needs one prediction.
- **D** is wrong because image generation doesn't classify text. It adds a step that does nothing useful.

**1.2 — Correct answer: D.** A Foundry resource provides shared services, governance, networking, quota, and billing. Each
Foundry project inside it keeps its own models, agents, tools, and knowledge, with its own access control (Section 1.3).
This gives the teams isolation with minimal administrative overhead.

- **A** is wrong because separate tenants split identity and governance completely. That is the opposite of central
  management.
- **B** is wrong because a shared project gives no asset or access isolation between the teams.
- **C** is wrong because hub-based projects are the classic architecture. New work should use a Foundry resource with
  Foundry projects.

**1.3 — Correct answer: A.** Azure Content Understanding is built for multimodal content (documents, images, video, and
audio) and turns it into structured, grounded output, so it suits mixed claim packets (Section 1.5).

- **B** is wrong because Document Intelligence works best on documents with a known structure. An invoice model alone
  would ignore the photos and the voice note.
- **C** is wrong because Azure Translator translates text. It doesn't extract structured fields.
- **D** is wrong because sentiment analysis scores opinion in text. It doesn't produce claim records from mixed media.

**1.4 — Correct answer: C.** Accountability means people stay answerable for what an AI system does. A deterministic
threshold that sends high-value refunds to a human, plus an audit log, keeps that responsibility with a person and makes
decisions traceable (Sections 1.7 and 1.8).

- **A** is wrong because higher temperature makes outputs less predictable, which hurts reliability and safety.
- **B** is wrong because prompt instructions alone can be overridden by persistent users. Policy limits that carry
  financial impact need an enforced control.
- **D** is wrong because a model card documents a model you get from the catalog. Editing documentation doesn't change
  how the system behaves.

**1.5 — Correct answer: B.** Data Zone Standard is pay-per-token and keeps inference processing inside the selected data
zone, such as the EU. That meets both the residency and the bursty-traffic requirements (Section 1.4, Table 1.3).

- **A** is wrong because Global Standard can route processing to any Azure region worldwide, which breaks the EU-only rule.
- **C** is wrong because batch jobs are asynchronous with a window of up to about 24 hours, which is unsuitable for live
  chat. It's also a global type.
- **D** is wrong because provisioned throughput reserves capacity for a fixed fee, which the team explicitly doesn't want.
  It also suits steady rather than bursty traffic, and the global variant doesn't guarantee EU processing.
