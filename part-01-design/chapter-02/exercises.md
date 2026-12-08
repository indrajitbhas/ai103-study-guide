# Chapter 2 Exercises: Establish the Azure and Microsoft Foundry Foundation

> **Last updated:** December 2026 · Labs use Python 3.11+ and the package versions listed in Appendix G.

These hands-on exercises reinforce the chapter. Run them in a dedicated resource group so that cleanup is a single operation, and review the cost notes in Appendix C before you start. Every lab is written for keyless (Microsoft Entra ID) authentication through `DefaultAzureCredential` unless a step states otherwise.

## Exercise 2.1: Provision the Tidewater Development Environment

**Objective:** Deploy a Foundry resource, project, and two model deployments with infrastructure as code.

**Estimated time:** 60 minutes

**Prerequisites:**

- An Azure subscription with permission to create resources and role assignments
- Azure CLI and Azure Developer CLI installed
- Python 3.11+

### Steps

1. Sign in and select your subscription.

   ```bash
   az login
   az account set --subscription "<your-subscription-id>"
   ```

2. Create a resource group with cost-tracking tags.

   ```bash
   az group create --name rg-tidewater-dev --location <region> \
     --tags project=ai103-book env=dev
   ```

3. Open `labs/ch02/infra/main.bicep` and review the parameters for the Foundry resource name, project name, and model deployment names.
4. Deploy the template.

   ```bash
   az deployment group create --resource-group rg-tidewater-dev \
     --template-file labs/ch02/infra/main.bicep --parameters labs/ch02/infra/dev.bicepparam
   ```

5. In the Foundry portal, confirm that the project lists a chat deployment and an embedding deployment.
6. Record the project endpoint in a local `.env` file (which is excluded by `.gitignore`).

### Expected Results

- A Foundry project with chat and embedding deployments in the chosen region.
- A deployment that can be re-run without creating duplicate resources.

### Cleanup

- Keep the resource group if you are continuing to Chapter 3; otherwise run `az group delete --name rg-tidewater-dev --yes --no-wait`.

## Exercise 2.2: Send Your First Keyless Request

**Objective:** Connect a Python application to the Foundry project without API keys.

**Estimated time:** 30 minutes

**Prerequisites:**

- Completed Exercise 2.1
- The Azure AI User (or equivalent) role on the project for your signed-in identity

### Steps

1. Create a virtual environment and install packages.

   ```bash
   python -m venv .venv && source .venv/bin/activate
   pip install -r labs/ch02/requirements.txt
   ```

2. Create `first_call.py` with keyless authentication.

   ```python
   import os
   from azure.identity import DefaultAzureCredential, get_bearer_token_provider
   from openai import AzureOpenAI

   token_provider = get_bearer_token_provider(
       DefaultAzureCredential(), "https://cognitiveservices.azure.com/.default"
   )
   client = AzureOpenAI(
       azure_endpoint=os.environ["AZURE_OPENAI_ENDPOINT"],
       azure_ad_token_provider=token_provider,
       api_version=os.environ["AZURE_OPENAI_API_VERSION"],
   )
   reply = client.chat.completions.create(
       model=os.environ["CHAT_DEPLOYMENT"],
       messages=[{"role": "user", "content": "In one sentence, what does Tidewater Logistics do?"}],
   )
   print(reply.choices[0].message.content)
   ```

3. Run the script and confirm a response is returned.
4. Temporarily remove your role assignment and re-run the script to observe the authorisation error, then restore the role.

### Expected Results

- A model response printed to the console using Entra ID authentication.
- A clear 401/403 error when the role assignment is missing.

### Cleanup

- Deactivate the virtual environment. Keep Azure resources for Chapter 3.

**Stretch goal:** Add a GitHub Actions workflow that runs `az bicep build` and your unit tests on every pull request.
