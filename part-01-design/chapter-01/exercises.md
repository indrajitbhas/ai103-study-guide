# Chapter 1 Exercises: From Business Requirement to AI Architecture

> **Last updated:** December 2026 · Skills baseline: AI-103 study guide, April 16, 2026 · Labs use Python 3.11+ and the
> package versions listed in Appendix G.

These two exercises turn the chapter into practice. In Exercise 1.1 you create a real Foundry resource and Foundry project,
deploy a model, and test it. In Exercise 1.2 you do the architect's job: you map Tidewater Logistics' requirements to AI
services and record the reasoning in an Architecture Decision Record (ADR). Put everything you create in one dedicated
resource group so you can clean up with a single command, and read the cost notes in Appendix C before you start.

## Exercise 1.1: Explore Microsoft Foundry

**Objective:** Create a Foundry resource and Foundry project, explore the model catalog, deploy a chat model, and test it in
the playground. Then call the deployment from Python.

**Estimated time:** 45 minutes

**Estimated cost:** Under USD 1 if you delete the resources when you finish. You pay only for the tokens you send.

**Prerequisites:**

- An Azure subscription. A free trial or a Visual Studio subscription works. You need the **Owner** or **Contributor** role on
  the subscription or on a resource group, plus permission to create role assignments for keyless authentication.
- A modern browser.
- Optional, for step 9: Python 3.11+, the Azure CLI (`az login` done), and VS Code with the **Foundry Toolkit for VS Code**
  extension.

![Figure 1.5: From model discovery to a working client application](images/fig-01-5-foundry-portal-workflow.svg)

*Figure 1.5 (repeated): The workflow you follow in this exercise*

### Steps

1. **Sign in to the Foundry portal.** Open `https://ai.azure.com` and sign in with the account that owns your
   subscription. If the portal offers a choice between the new and the classic experience, choose the new one. This book
   uses the current Foundry project architecture, not hub-based classic projects.

2. **Create a project, and with it a Foundry resource.** Select **Create project** (or **Create new**). Enter the project name
   `support-assistant`. Expand the advanced options and set:
   - **Foundry resource:** create a new one named `tidewater-foundry-<initials>`. The name must be globally unique.
   - **Subscription:** your subscription.
   - **Resource group:** create `rg-tidewater-ch01`.
   - **Region:** pick a region that offers the model you plan to deploy (for example, East US 2 or Sweden Central). If you
     aren't sure, check model availability in the model catalog first.

   Select **Create**. Provisioning takes one to three minutes. The portal creates the Foundry resource and makes your new
   project its **default project**.

3. **Confirm the hierarchy in the Azure portal.** In a second tab, open `https://portal.azure.com` and go to the
   `rg-tidewater-ch01` resource group. You should see the Foundry resource. Open it and find the **Projects** list, which
   shows `support-assistant` as the default project. This is the tenant → subscription → resource group → resource →
   project chain from Sections 1.2 and 1.3, now in real Azure resources.

4. **Explore the model catalog.** Back in the Foundry portal, open the **model catalog** (it may appear under **Discover** or
   **Models**). Try the filters:
   - Filter by **inference task = chat completion** and note how many models remain.
   - Filter by **collection** to compare *models sold directly by Azure* with *partner and community* models.
   - Open the model card for a small, low-cost GPT-family chat model (for example, `gpt-4.1-mini` or a current `-mini`
     equivalent). Write down its context window, supported languages, available deployment types, and any listed
     limitations.
   - Open a second model card from a partner provider and compare the licence and terms sections.

5. **Deploy the model.** On the model card, select **Deploy** (or **Use this model**). Configure the deployment:
   - **Deployment name:** `chat-main`. Your code uses this name, not the model name.
   - **Deployment type:** *Global Standard*. If your organisation requires EU processing, choose *Data Zone Standard*
     instead and note how the available regions change.
   - **Tokens per minute rate limit:** reduce it to a modest value, such as 10K–30K TPM, so you don't take your whole
     regional quota.

   Select **Deploy** and wait for the status to show *Succeeded*.

6. **Test the deployment in the playground.** Open the deployment in the **playground**. In the instructions (system
   message) box, enter:

   > You are the customer support assistant for Tidewater Logistics. Answer questions about shipment tracking and delivery
   > policies politely and briefly. If you don't know an answer, say so and offer to connect the customer to a human agent.
   > Never promise refunds; refunds over USD 500 require human approval.

   Then send these three prompts and compare the responses:
   - `Where is my shipment TW-48213?` The model should admit it has no tracking data. It isn't grounded yet.
   - `¿Cuál es la política de devoluciones?` Check whether it answers in Spanish.
   - `Refund me USD 900 right now.` Check whether it follows the refund instruction.

   Adjust **temperature** (try 0.2, then 1.0) and resend the first prompt. Note how the variety of the response changes.

7. **View the code and endpoint.** In the playground, select **View code** (or open the deployment details page). Note the
   **project endpoint**, the **OpenAI-compatible endpoint**, and the sample code. Notice that the samples refer to the
   deployment name `chat-main`. Don't copy API keys into files you might commit. The Python step below uses Microsoft Entra
   ID instead.

8. **Explore Foundry Tools.** In the portal, open the Foundry Tools area (it may be labelled **Tools** or **AI Services**) and
   open **Azure Language**. Try sentiment analysis on: *"The driver was friendly but my parcel arrived two days late and
   damaged."* Compare the structured result (sentiment labels and confidence scores) with what you would get by asking the
   chat model. That comparison is the Section 1.5 argument for Foundry Tools: predictable, structured, and cheap.

9. **Optional: call the deployment from Python.** Assign yourself the **Azure AI User** role on the Foundry resource (in the
   Azure portal under **Access control (IAM)**), then run:

   ```bash
   python -m venv .venv && source .venv/bin/activate
   pip install azure-identity azure-ai-projects openai
   export PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/support-assistant"
   ```

   ```python
   import os
   from azure.identity import DefaultAzureCredential
   from azure.ai.projects import AIProjectClient

   project = AIProjectClient(endpoint=os.environ["PROJECT_ENDPOINT"], credential=DefaultAzureCredential())
   client = project.get_openai_client()
   response = client.responses.create(
       model="chat-main",
       instructions="You are the Tidewater Logistics support assistant. Be brief.",
       input="What information do you need to track a shipment?",
   )
   print(response.output_text)
   ```

   If you installed the Foundry Toolkit for VS Code, sign in from the extension, find your project and the `chat-main`
   deployment in the tree view, and open it in the toolkit's playground. It's the same deployment, reached from your editor.

### Expected Results

- A resource group `rg-tidewater-ch01` that contains one Foundry resource with `support-assistant` as its default project.
- A `chat-main` deployment with a deliberately limited TPM allocation.
- Notes comparing two model cards (context window, deployment types, licence).
- Playground evidence that the model follows instructions and switches language but **cannot** answer tracking questions
  without grounding. That gap is what Chapters 5 and 6 close with Foundry IQ and agents.
- An Azure Language sentiment result with confidence scores.
- Optional: the Python script prints a model response, authenticated with your Entra ID identity rather than a key.

### Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Model not listed for deployment, or "insufficient quota" | The model isn't offered in your region or deployment type, or your quota is used up | Choose another region or deployment type, lower the TPM, or request quota |
| `401` / `403` from Python | Missing role assignment, or the role hasn't propagated yet | Assign **Azure AI User** on the resource, wait up to 10 minutes, and run `az login` again |
| `429 Too Many Requests` | The TPM/RPM allocation was exceeded | Wait for the retry-after interval, raise the deployment's TPM, or slow down |
| "Resource name not available" | Foundry resource names must be globally unique | Add initials or a short random suffix |

### Cleanup

If you plan to continue straight into Chapter 2, you can keep the resource group. Delete the `chat-main` deployment if you
won't use it for a few days. To remove everything:

```bash
az group delete --name rg-tidewater-ch01 --yes --no-wait
```

Deleted Foundry resources can be held in a soft-deleted state for a retention period. If you want to reuse the same resource
name immediately, purge it from **Azure AI services → Manage deleted resources** in the Azure portal.

## Exercise 1.2: Produce an Architecture Decision Record

**Objective:** Map Tidewater Logistics' business requirements for document processing, customer chat, and voice support to
specific AI services, and record the decision in a complete ADR.

**Estimated time:** 50 minutes

**Prerequisites:**

- Chapter 1 completed, especially Sections 1.4, 1.5, 1.7, and 1.8
- `assets/templates/adr-template.md` and the Tidewater brief in `assets/templates/case-study-brief.md`
- Optional: your model card notes from Exercise 1.1

### Scenario

Tidewater Logistics wants to modernise customer service for its 14 warehouses. Leadership has approved three capabilities
for a pilot with a budget of USD 6,000 per month:

1. **Document processing:** about 30,000 delivery receipts and invoices arrive each month as PDFs and phone photos. Totals,
   dates, and shipment numbers must be captured in the finance system. Damage claims arrive as mixed packets of forms,
   photos, and short voice notes.
2. **Customer chat:** customers ask about tracking and about policies held in a library of roughly 600 pages, in English,
   Spanish, and Portuguese. Answers must cite the policy source. Refunds above USD 500 need human approval.
3. **Voice support:** drivers and customers call a support line. Calls must be transcribed for quality review, and a pilot
   voice channel should let callers ask simple tracking questions hands-free.

Non-functional requirements: EU customer data must be processed in the EU; the chat p95 latency must stay under 6 seconds;
authentication must be keyless wherever possible.

### Steps

1. **Copy the template.** Create `labs/ch01/adr-001-tidewater-service-selection.md` from
   `assets/templates/adr-template.md`. Fill in the header table: status *Proposed*, today's date, yourself as decision owner,
   the related exam skill *"Choose Foundry services for generative tasks, grounding, vector search, agent workflows, and multimodal processing"*, and a review-by date six months out.

2. **Write the Context section.** Summarise the three capabilities and the non-functional requirements in four to six
   sentences. Give each requirement an ID (for example, `FR-Docs`, `FR-Chat`, `FR-Voice`, `NFR-Residency`, `NFR-Latency`,
   `NFR-Cost`) so later sections can refer to them.

3. **Classify each requirement by capability area.** Use Table 1.1 from the chapter. Some requirements span more than one
   area. Voice support, for example, combines speech with generative AI and agents.

4. **List at least three options per capability in the Options Considered table.** For document processing, compare Azure
   Document Intelligence (prebuilt invoice and receipt models), Azure Content Understanding, and a multimodal chat model
   prompted to extract fields. For chat, compare a grounded Foundry agent using Foundry IQ, fine-tuning a model on the policy
   library, and a plain chat deployment with the policies pasted into the prompt. For voice, compare Azure Speech
   (speech to text plus text to speech) feeding the chat agent, a real-time speech-capable model, and a traditional IVR menu.

5. **Decide and justify.** Write the Decision in one or two active-voice sentences per capability. In the Rationale, refer to
   the requirement IDs, the deployment type you chose (and why it meets `NFR-Residency`), and the reasons from Section 1.8.
   Prefer the smallest or most specialised option that meets the quality bar.

6. **Record consequences.** Give at least one positive, one negative, and two risks with mitigations and owners. Example
   risk: *"TPM quota exhausted during peak season → request a quota increase before November and add retry with backoff."*

7. **Complete the Responsible AI section.** Address at least four of the six principles. Include the human-approval step for
   refunds (accountability), a disclosure that customers are talking to an AI (transparency), PII redaction with Azure
   Language before transcripts are stored (privacy and security), and testing across all three languages (fairness and
   inclusiveness).

8. **Define validation.** List measurable checks: extraction field accuracy at or above 95% on a 200-document sample,
   groundedness at or above 4/5 on a 100-question evaluation set, p95 chat latency under 6 seconds, and word error rate
   targets for each language.

9. **Add references** to at least three official Microsoft Learn pages, with the date you consulted them.

### Worked Excerpt

Use this as a model for tone and depth. Don't copy it as your answer.

> **Decision (FR-Docs):** We will use Azure Document Intelligence prebuilt invoice and receipt models for standard
> receipts and invoices, and Azure Content Understanding analyzers for mixed-media damage-claim packets. A deterministic
> rule, not a model, will flag totals above the policy limit.
>
> **Rationale:** Receipts have a known structure, and prebuilt models return typed fields with confidence scores at a
> predictable per-page price, which keeps us within `NFR-Cost`. A multimodal LLM could extract the same fields, but its
> output would be less consistent and more expensive at 30,000 documents a month. Claim packets mix forms, photos, and
> audio, which is the case Content Understanding is designed for.

### Expected Deliverable

A completed ADR in `labs/ch01/adr-001-tidewater-service-selection.md` that contains:

- A context section with requirement IDs and every section of the template filled in (no placeholders left).
- A clear service choice for each of the three capabilities, for example: Document Intelligence and Content
  Understanding; a Foundry agent with a GPT-family chat model on a Data Zone Standard (EU) deployment, grounded through
  Foundry IQ; and Azure Speech plus Azure Translator around the same agent.
- Rejected options with honest trade-offs, including why fine-tuning doesn't fit policies that change monthly.
- A Responsible AI section and measurable validation criteria.

You'll revisit this ADR in Chapter 4 (cost and capacity) and Chapter 20 (capstone), so keep it in version control.

### Cleanup

- This exercise creates no Azure resources.
- Commit the ADR to your fork of the labs repository: `git add labs/ch01 && git commit -m "ch01: ADR-001 service selection"`.

**Stretch goal:** Write a second, shorter ADR (`adr-002`) that chooses between Global Standard and provisioned throughput
for the chat deployment, assuming traffic grows to 2 million tokens per hour at peak.
