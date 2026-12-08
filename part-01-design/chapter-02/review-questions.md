# Chapter 2 Review Questions: Establish the Azure and Microsoft Foundry Foundation

> **Last updated:** December 2026 · Questions are original, written by the author, and are not taken from any exam.

Answer each question before you check the answer key at the end of this file. Treat any question you miss, or guess correctly, as a signal to revisit the referenced section.

### Question 2.1

Which setting is configured at the Foundry resource level rather than the project level?

- **A.** Agent instructions
- **B.** Network access and private endpoints
- **C.** Evaluation datasets
- **D.** Uploaded files for an agent thread

### Question 2.2

A regulated customer requires that inference data is processed only within a defined geography while still benefiting from pooled capacity. Which deployment type fits best?

- **A.** Data zone standard
- **B.** Global standard
- **C.** Global batch
- **D.** Developer tier with no residency controls

### Question 2.3

What is the main benefit of referencing a model deployment by name in application code?

- **A.** It removes the need for authentication
- **B.** It reduces token usage
- **C.** It enables image generation
- **D.** It lets you upgrade or swap the underlying model without code changes

### Question 2.4

Which credential approach is recommended for an application running in Azure that calls a Foundry project?

- **A.** An API key stored in appsettings.json
- **B.** A personal access token
- **C.** A managed identity used through DefaultAzureCredential
- **D.** A shared storage account key

### Question 2.5

In a CI/CD pipeline for a generative AI app, what should gate promotion to production?

- **A.** The number of commits
- **B.** Evaluation results meeting agreed quality and safety thresholds
- **C.** The size of the Bicep file
- **D.** Manual copy of prompts into the portal

---

## Answer Key and Explanations

**2.1 — Correct answer: B.** Networking, encryption, and quotas are resource-level concerns shared by projects. Agents, evaluations, and files belong to projects.

**2.2 — Correct answer: A.** Data zone deployments keep processing within a defined geographic zone while offering more capacity than a single region. Global options may process data in any region.

**2.3 — Correct answer: D.** Applications address deployments by name, so the model version behind a deployment can change through configuration and deployment policy instead of code edits.

**2.4 — Correct answer: C.** Managed identities with Entra ID provide keyless authentication, automatic rotation, and role-based access control.

**2.5 — Correct answer: B.** Evaluation thresholds provide objective evidence that a change does not regress quality or safety before it reaches users.
