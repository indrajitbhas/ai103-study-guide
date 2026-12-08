# Chapter 1 Exercises: From Business Requirement to AI Architecture

> **Last updated:** December 2026 · Labs use Python 3.11+ and the package versions listed in Appendix G.

These hands-on exercises reinforce the chapter. Run them in a dedicated resource group so that cleanup is a single operation, and review the cost notes in Appendix C before you start. Every lab is written for keyless (Microsoft Entra ID) authentication through `DefaultAzureCredential` unless a step states otherwise.

## Exercise 1.1: Build a Task Inventory for Tidewater Logistics

**Objective:** Convert a business brief into a structured task inventory with measurable success criteria.

**Estimated time:** 40 minutes

**Prerequisites:**

- The Tidewater brief in `assets/templates/case-study-brief.md`
- A text editor or spreadsheet

### Steps

1. Read the Tidewater Logistics brief and highlight every verb that implies an AI task (answer, extract, classify, route, translate).
2. Create a table with columns: Task, Actor, Input modality, Output contract, Latency budget, Quality metric, Cost of error.
3. Fill in at least six rows, splitting any task that mixes two modalities or two outputs.
4. Mark each task as Generative, Extractive, Analytical, or Deterministic.
5. For every Deterministic task, write one sentence explaining why no model is required.
6. Save the inventory as `labs/ch01/task-inventory.md` for reuse in Chapters 2–4.

### Expected Results

- A task inventory with six or more well-bounded tasks and a measurable metric for each.
- At least one task identified as better served by rules or classic search than by an LLM.

### Cleanup

- No Azure resources are created in this exercise.

## Exercise 1.2: Draft a Model Selection Matrix and ADR

**Objective:** Justify model and service choices for three tasks and record them in an ADR.

**Estimated time:** 45 minutes

**Prerequisites:**

- Completed Exercise 1.1
- Access to the Microsoft Foundry model catalog (browsing does not require deployment)

### Steps

1. Pick three tasks from your inventory: one conversational, one extraction, one image-related.
2. For each task, shortlist two candidate models or Foundry Tools from the model catalog and note context window, modality support, and regional availability.
3. Score each candidate from 1 to 5 on quality fit, latency, cost, and governance.
4. Select a winner per task and write the reason in one sentence.
5. Copy `assets/templates/adr-template.md` to `labs/ch01/adr-001-model-selection.md` and complete every section, including the decision date.

### Expected Results

- A scored matrix for three tasks with a defensible winner for each.
- A dated ADR that lists the rejected options and their trade-offs.

### Cleanup

- No Azure resources are created in this exercise.

**Stretch goal:** Add a fourth task that could use a small language model and estimate the monthly cost difference versus a frontier model.
