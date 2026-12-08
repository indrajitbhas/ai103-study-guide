# Chapter 9 Exercises: Give an Agent a Role, Tools, and Boundaries

> **Last updated:** December 2026 · Labs use Python 3.11+ and the package versions listed in Appendix G.

These hands-on exercises reinforce the chapter. Run them in a dedicated resource group so that cleanup is a single operation, and review the cost notes in Appendix C before you start. Every lab is written for keyless (Microsoft Entra ID) authentication through `DefaultAzureCredential` unless a step states otherwise.

## Exercise 9.1: Create the Shipment Agent

**Objective:** Create an agent with instructions, a knowledge tool, and a custom function.

**Estimated time:** 60 minutes

**Prerequisites:**

- Foundry project with chat deployment
- Knowledge index from Chapter 6
- `azure-ai-projects` and `azure-identity` installed

### Steps

1. Write agent instructions in `labs/ch09/instructions.md` covering purpose, allowed actions, prohibited actions, and escalation.
2. Define the `get_shipment_status` function with a JSON schema that requires a tracking number matching `^TW[0-9]{8}$`.
3. Connect the Azure AI Search index as a knowledge tool.
4. Create the agent in your project using the Foundry SDK, referencing your chat deployment by name.
5. Start a conversation, ask for a shipment status, and confirm the tool call and its arguments in the run details.
6. Ask an out-of-scope question (for example, stock tips) and confirm a polite refusal.

### Expected Results

- The agent calls the correct tool with valid arguments.
- Out-of-scope requests are refused according to instructions.

### Cleanup

- Delete test conversations; keep the agent for Chapter 10.

## Exercise 9.2: Validate Tool Arguments and Handle Errors

**Objective:** Protect a write tool with validation and graceful error handling.

**Estimated time:** 40 minutes

**Prerequisites:**

- Completed Exercise 9.1

### Steps

1. Add an `open_claim` function that requires tracking number, damage category (enum), and description.
2. Validate arguments server-side with Pydantic before executing.
3. Return structured errors (not exceptions) to the agent when validation fails.
4. Test with a malformed tracking number and confirm the agent asks the user for a correction.
5. Set a maximum number of tool calls per run.

### Expected Results

- Invalid arguments never reach the backend.
- The agent recovers by asking clarifying questions.

### Cleanup

- None.
