# Chapter 14 Exercises: Generate and Edit Visual Content Responsibly

> **Last updated:** December 2026 · Labs use Python 3.11+ and the package versions listed in Appendix G.

These hands-on exercises reinforce the chapter. Run them in a dedicated resource group so that cleanup is a single operation, and review the cost notes in Appendix C before you start. Every lab is written for keyless (Microsoft Entra ID) authentication through `DefaultAzureCredential` unless a step states otherwise.

## Exercise 14.1: Generate and Edit Training Illustrations

**Objective:** Create and refine images for a packing guide.

**Estimated time:** 45 minutes

**Prerequisites:**

- An image-generation deployment in your Foundry resource

### Steps

1. Generate an illustration of a correctly packed parcel at 1024×1024 with a technical illustration style.
2. Create a mask over the label area and inpaint a generic 'Fragile' label.
3. Generate two variations and choose the clearest one.
4. Save outputs with provenance metadata (prompt, model, deployment, date) in a JSON sidecar file.

### Expected Results

- A final illustration with an edited label and a provenance record.

### Cleanup

- Delete unused generated assets from storage.

## Exercise 14.2: Screen Uploads for Unsafe Content and Embedded Instructions

**Objective:** Block unsafe images and neutralise injection via embedded text.

**Estimated time:** 40 minutes

**Prerequisites:**

- Azure AI Content Safety access
- Sample images in `labs/ch14/uploads/` including one with embedded instructions

### Steps

1. Analyse each image with Content Safety and record category severities.
2. Extract embedded text with OCR.
3. Pass extracted text through a prompt-injection check before it reaches any model prompt.
4. Reject or quarantine images that exceed thresholds or contain injection attempts.

### Expected Results

- The injection image is quarantined; safe images pass.

### Cleanup

- Clear the quarantine folder.
