# Appendix B: Python and Azure Prerequisites

> **Last updated:** December 2026

The AI-103 audience profile expects experience developing applications in Python and familiarity with AI, generative AI, and
Azure services. This appendix lists what you should know before Chapter 1 and how to fill gaps quickly.

## B.1 Python Skills Checklist

You should be comfortable with the following. Each item is used in the labs.

- Creating and activating virtual environments (`python -m venv`) and installing packages with `pip` and `requirements.txt`.
- Functions, classes, type hints, `dataclasses`, and `enum`.
- Reading environment variables (`os.environ`) and using `.env` files with `python-dotenv`.
- Working with JSON (`json`), files and paths (`pathlib`), and JSON Lines datasets.
- Exception handling and simple retry logic.
- Asynchronous basics (`async`/`await`) for streaming and real-time audio examples.
- Data validation with `pydantic` models.
- Simple web APIs with `fastapi` and `uvicorn`.
- Running tests with `pytest`.

## B.2 Azure Concepts Checklist

- Microsoft Entra ID tenants, users, groups, service principals, and managed identities.
- Subscriptions, resource groups, regions, and resource providers.
- Azure role-based access control (RBAC): role definitions, assignments, scopes; control plane vs. data plane.
- Virtual networks, private endpoints, and private DNS zones at a conceptual level.
- Azure Storage accounts and blob containers.
- Azure Monitor, Log Analytics, and Application Insights basics.
- Cost Management budgets and alerts.

## B.3 Accounts and Subscriptions

1. An Azure subscription where you can create resources and role assignments. A free or pay-as-you-go subscription works for
   most labs; some models or features require specific regions or approval.
2. A GitHub account for the companion repository and the CI/CD exercises.
3. A Microsoft Learn profile for the official practice assessment and exam scheduling.

> **Cost warning:** Labs create billable resources. Set a budget alert (Chapter 4) before you start and delete resources after
> each session (Appendix C).

## B.4 Workstation Setup

| Tool | Purpose | Install check |
|---|---|---|
| Python 3.11+ | Lab code | `python --version` |
| Azure CLI | Resource management and sign-in | `az version` |
| Azure Developer CLI (`azd`) | Environment provisioning | `azd version` |
| Git | Source control | `git --version` |
| Visual Studio Code | Editor, with Python and Bicep extensions | — |
| Docker (optional) | Containerised deployment labs | `docker --version` |

## B.5 Core Python Packages

Install per chapter from `labs/chNN/requirements.txt`. The packages used across the book include:

`azure-identity`, `azure-ai-projects`, `azure-ai-agents`, `azure-ai-evaluation`, `azure-search-documents`,
`azure-ai-contentsafety`, `azure-ai-textanalytics`, `azure-ai-documentintelligence`, `azure-cognitiveservices-speech`,
`azure-monitor-opentelemetry`, `openai`, `pydantic`, `python-dotenv`, `tiktoken`, `tenacity`, `fastapi`, `uvicorn`, `pytest`.

Exact versions verified for this edition are listed in Appendix G.

## B.6 Recommended Warm-Up Learning

- Microsoft Learn: *Get started with AI on Azure* and *Develop generative AI apps in Azure* learning paths.
- Python documentation tutorial sections on modules, virtual environments, and `asyncio`.
- Azure fundamentals material on identity, governance, and networking.
