# Appendix G: Tested Versions and Verification Dates

> **Last updated:** December 2026

Cloud services and SDKs change frequently. This appendix records the baseline used for each edition. Before publication of any
edition, every lab is re-run against this baseline and the **Verified on** column is updated. Rows marked *Pending* have not yet
been verified for this manuscript version.

## G.1 Exam Baseline

| Item | Value |
|---|---|
| Exam | AI-103: Developing AI Apps and Agents on Azure |
| Skills outline version | Skills measured as of April 16, 2026 |
| Study guide page last checked | December 2026 (page showed "Last updated on 10/31/2026") |
| Book manuscript version | 1.0.0-draft |

## G.2 Language and Tools

| Component | Baseline | Verified on |
|---|---|---|
| Python | 3.11 / 3.12 | Pending |
| Azure CLI | Latest 2.x at time of verification | Pending |
| Azure Developer CLI | Latest 1.x at time of verification | Pending |
| Bicep | Latest at time of verification | Pending |

## G.3 Python Packages

| Package | Baseline version | Used in chapters | Verified on |
|---|---|---|---|
| azure-identity | Latest stable | All | Pending |
| azure-ai-projects | Latest stable | 2, 8, 9–12, 19 | Pending |
| azure-ai-agents | Latest stable | 9–12 | Pending |
| azure-ai-evaluation | Latest stable | 8, 12, 18 | Pending |
| openai | Latest 1.x/2.x stable | 2, 4, 5, 7, 13–16 | Pending |
| azure-search-documents | Latest stable | 3, 6, 7 | Pending |
| azure-ai-contentsafety | Latest stable | 14, 18 | Pending |
| azure-ai-textanalytics | Latest stable | 15 | Pending |
| azure-ai-documentintelligence | Latest stable | 17 | Pending |
| azure-cognitiveservices-speech | Latest stable | 16 | Pending |
| azure-monitor-opentelemetry | Latest stable | 12 | Pending |
| pydantic | 2.x | 5, 9, 10 | Pending |
| tiktoken, tenacity, fastapi, uvicorn, pytest | Latest stable | Various | Pending |

## G.4 Services and API Versions

| Service | API version / model | Region tested | Verified on |
|---|---|---|---|
| Microsoft Foundry project endpoint | Record version used | Record region | Pending |
| Chat model deployment | Record model and version | Record region | Pending |
| Embedding model deployment | Record model and dimensions | Record region | Pending |
| Azure AI Search | Record REST API version | Record region | Pending |
| Content Understanding | Record API version | Record region | Pending |
| Speech | Record SDK version | Record region | Pending |

## G.5 Update Procedure

1. Check the official study guide for outline changes and record the date.
2. Pin package versions in each `labs/chNN/requirements.txt` and re-run the labs.
3. Update this appendix, the copyright page, the Preface, and chapter headers with the new **Last updated** date.
4. Record the changes in `CHANGELOG.md` and bump the version in `book.yaml`.
5. Republish the Kindle and print editions through KDP and notify readers of significant updates.
