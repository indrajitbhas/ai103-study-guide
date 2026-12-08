# Chapter 5 Exercises: Engineer Prompts and Structured Responses

> **Last updated:** December 2026 · Labs use Python 3.11+ and the package versions listed in Appendix G.

These hands-on exercises reinforce the chapter. Run them in a dedicated resource group so that cleanup is a single operation, and review the cost notes in Appendix C before you start. Every lab is written for keyless (Microsoft Entra ID) authentication through `DefaultAzureCredential` unless a step states otherwise.

## Exercise 5.1: Build a Prompt Template and Test Harness

**Objective:** Compare three prompt variants on a labelled set of customer emails.

**Estimated time:** 60 minutes

**Prerequisites:**

- Chat deployment from Chapter 2
- Sample emails in `labs/ch05/data/emails.jsonl`

### Steps

1. Write a zero-shot system prompt that classifies intent and urgency.
2. Create a few-shot variant with three labelled examples.
3. Create a decomposition variant that first extracts facts, then classifies.
4. Run all three variants over the 30 sample emails at temperature 0.
5. Record accuracy, average prompt tokens, and average latency per variant.
6. Commit the winning prompt to `prompts/support-triage.prompty` with its scores in the commit message.

### Expected Results

- A comparison table showing accuracy, tokens, and latency per variant.
- A versioned winning prompt.

### Cleanup

- No new Azure resources are created.

## Exercise 5.2: Enforce a JSON Schema

**Objective:** Return validated, schema-conformant ticket data from the model.

**Estimated time:** 40 minutes

**Prerequisites:**

- Completed Exercise 5.1
- `pydantic` installed

### Steps

1. Define the ticket schema.

   ```python
   from enum import Enum
   from pydantic import BaseModel, Field

   class Urgency(str, Enum):
       low = "low"
       normal = "normal"
       high = "high"

   class Ticket(BaseModel):
       intent: str = Field(description="Primary customer intent, e.g. 'delivery_status'")
       urgency: Urgency
       order_number: str | None = Field(description="Order number if present, else null")
       draft_reply: str
   ```

2. Call the chat completion API with the schema as a strict structured-output response format.
3. Parse the response into the `Ticket` model and log any validation errors.
4. Send an email that contains no order number and confirm `order_number` is null rather than invented.
5. Add a reflection step that checks the draft reply for policy compliance and revises it if needed.

### Expected Results

- Every response parses into a valid `Ticket`.
- Missing values are returned as null, not fabricated.

### Cleanup

- None required.
