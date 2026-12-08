# Appendix C: Lab Setup, Troubleshooting, and Cleanup

> **Last updated:** December 2026

## C.1 Standard Lab Environment

All labs assume the following conventions:

- **Resource groups:** `rg-tidewater-dev` (Chapters 2–18) and `rg-tidewater-capstone` (Chapter 19).
- **Tags:** `project=ai103-book`, `env=<dev|capstone>`, `owner=<your-alias>`.
- **Authentication:** Microsoft Entra ID via `DefaultAzureCredential`; local (key) authentication disabled from Chapter 3.
- **Configuration:** a `.env` file per lab folder (never committed) containing endpoints and deployment names.

Example `.env` (values are illustrative):

```bash
AZURE_AI_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_API_VERSION="<api-version-from-appendix-g>"
CHAT_DEPLOYMENT="chat"
EMBEDDING_DEPLOYMENT="embedding"
AZURE_SEARCH_ENDPOINT="https://<search>.search.windows.net"
AZURE_SEARCH_INDEX="tidewater-knowledge"
```

## C.2 Setup Checklist

1. Sign in: `az login` and `az account set --subscription <id>`.
2. Confirm the region supports the models and features you need (check the model availability pages listed in Appendix E).
3. Create the resource group with tags.
4. Deploy the Chapter 2 infrastructure template.
5. Assign yourself the required data-plane roles (Chapter 3).
6. Create and activate a Python virtual environment; install the chapter's requirements.
7. Create a budget alert for the resource group.

## C.3 Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| `401 Unauthorized` / `403 Forbidden` | Missing data-plane role, wrong tenant, or role not yet propagated | Assign the correct role at the right scope; wait a few minutes; run `az account show` to confirm the tenant |
| `DefaultAzureCredential failed to retrieve a token` | Not signed in, or credential chain picks the wrong identity | Run `az login`; set `AZURE_CLIENT_ID` for user-assigned identities; use an explicit credential |
| `404 DeploymentNotFound` | Deployment name mismatch or wrong endpoint | Check the deployment name in the portal and your `.env` |
| `429 Too Many Requests` | Rate limit exceeded | Retry with backoff; increase TPM allocation; reduce prompt size (Chapter 4) |
| Content filtered response | Input or output triggered a safety policy | Inspect filter results; adjust inputs; review policy (Chapter 18) |
| Search returns no results | Indexer failed, wrong index name, or missing OCR | Check indexer execution history and index document count (Chapter 6) |
| Vector dimension error | Embedding model dimension does not match field | Align field dimensions with the embedding model |
| Private endpoint DNS failure | Missing private DNS zone link | Link the private DNS zone to the virtual network (Chapter 3) |
| Model not available in region | Regional availability | Choose another region or deployment type |

## C.4 Cost Control

- Delete resources at the end of every session unless the next chapter needs them.
- Use the smallest viable tiers (for example, Basic for Azure AI Search) in labs.
- Disable indexer schedules and continuous evaluations when not in use.
- Prefer standard (pay-per-token) deployments for labs; never purchase provisioned throughput for practice.
- Review Cost Management daily while running labs.

## C.5 Cleanup

```bash
# Delete everything created for the book
az group delete --name rg-tidewater-dev --yes --no-wait
az group delete --name rg-tidewater-capstone --yes --no-wait

# Purge soft-deleted Foundry / Cognitive Services resources if you need to reuse names
az cognitiveservices account list-deleted -o table
az cognitiveservices account purge --name <name> --resource-group <rg> --location <region>
```

After deletion, confirm in Cost Management that no charges continue to accrue, and remove role assignments and app
registrations created for CI/CD.
