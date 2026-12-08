# Chapter 3 Exercises: Secure Access, Data, and Actions

> **Last updated:** December 2026 · Labs use Python 3.11+ and the package versions listed in Appendix G.

These hands-on exercises reinforce the chapter. Run them in a dedicated resource group so that cleanup is a single operation, and review the cost notes in Appendix C before you start. Every lab is written for keyless (Microsoft Entra ID) authentication through `DefaultAzureCredential` unless a step states otherwise.

## Exercise 3.1: Replace Keys with Managed Identity

**Objective:** Remove API keys from the Tidewater environment and use role-based access throughout.

**Estimated time:** 50 minutes

**Prerequisites:**

- Environment from Chapter 2
- Owner or User Access Administrator role on the resource group

### Steps

1. Enable a system-assigned managed identity on the Azure AI Search service.
2. Grant the search identity read access to the Storage container that holds source documents.
3. Grant your developer identity a data-plane role on the Foundry project and on the search index.
4. Disable local (key) authentication on the Foundry resource.

   ```bash
   az resource update --ids <foundry-resource-id> --set properties.disableLocalAuth=true
   ```

5. Re-run `first_call.py` from Chapter 2 and confirm it still works without keys.
6. Attempt a call with an API key and confirm it is rejected.

### Expected Results

- All calls succeed using Entra ID tokens.
- Key-based requests fail with an authentication error.

### Cleanup

- Keep the configuration; later chapters assume keyless access.

## Exercise 3.2: Apply Document-Level Security in Search

**Objective:** Ensure users only retrieve documents their group is allowed to see.

**Estimated time:** 40 minutes

**Prerequisites:**

- An Azure AI Search index with a filterable `allowed_groups` field (sample data in `labs/ch03/data`)

### Steps

1. Upload the sample documents, each tagged with one or more allowed groups.
2. Write a query helper that accepts the caller's group IDs and adds a `search.in` filter on `allowed_groups`.
3. Query as a 'claims' user and as a 'support' user and compare the results.
4. Log the applied filter alongside each query for auditability.

### Expected Results

- The same query returns different documents depending on the caller's groups.
- Audit logs show which filter was applied.

### Cleanup

- Delete the sample index if you no longer need it.

**Stretch goal:** Investigate the built-in document-level access control features of Azure AI Search and compare them with manual filtering.
