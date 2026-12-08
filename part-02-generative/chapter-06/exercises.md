# Chapter 6 Exercises: Prepare Information for Retrieval

> **Last updated:** December 2026 · Labs use Python 3.11+ and the package versions listed in Appendix G.

These hands-on exercises reinforce the chapter. Run them in a dedicated resource group so that cleanup is a single operation, and review the cost notes in Appendix C before you start. Every lab is written for keyless (Microsoft Entra ID) authentication through `DefaultAzureCredential` unless a step states otherwise.

## Exercise 6.1: Create a Hybrid-Ready Index

**Objective:** Design and create an index with text, metadata, security, and vector fields.

**Estimated time:** 45 minutes

**Prerequisites:**

- Azure AI Search (Basic tier or higher)
- Embedding deployment from Chapter 2
- `azure-search-documents` installed

### Steps

1. Open `labs/ch06/index_schema.py` and review the field definitions.
2. Set the vector dimensions to match your embedding deployment.
3. Add a vector search profile using HNSW and a vectorizer that references the embedding deployment.
4. Add a semantic configuration with `title` as the title field and `content` as the content field.
5. Create the index and confirm it appears in the portal with the expected fields.

### Expected Results

- An index named `tidewater-knowledge` with keyword, vector, and semantic capabilities.

### Cleanup

- Keep the index for Chapter 7.

## Exercise 6.2: Build and Monitor the Ingestion Pipeline

**Objective:** Ingest mixed-format documents with OCR, chunking, enrichment, and embeddings.

**Estimated time:** 75 minutes

**Prerequisites:**

- Completed Exercise 6.1
- Sample documents uploaded to the `knowledge` container

### Steps

1. Create a data source that points to the `knowledge` container using managed identity.
2. Create a skillset with OCR, layout, text split (with overlap), and embedding skills.
3. Create an indexer with field mappings and index projections for chunks.
4. Run the indexer and review execution history for errors and warnings.
5. Write a quality script that reports chunk count per document, empty chunks, and average chunk length.
6. Fix one deliberately corrupted document and re-run the indexer incrementally.

### Expected Results

- All sample documents indexed as chunks with embeddings and metadata.
- A quality report with no empty chunks.

### Cleanup

- Disable the indexer schedule to avoid unnecessary runs.

**Stretch goal:** Add a custom web API skill hosted in Azure Functions that tags each chunk with a Tidewater document category.
