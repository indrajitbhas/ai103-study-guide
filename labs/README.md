# Companion Labs

> **Last updated:** December 2026 · **Skills baseline:** AI-103 skills measured as of April 16, 2026

This folder holds the Python code for the hands-on exercises. Each chapter's `exercises.md` tells you which files to
create or run; finished reference solutions are added to `labs/chNN/` as each chapter is technically verified (see the
"Verified on" column in Appendix G).

## Layout

```
labs/
├── requirements.txt        # Book-wide superset of packages (convenient for a single virtual environment)
├── .env.example            # Environment variables used by the labs — copy to .env, never commit .env
└── chNN/                   # One folder per chapter, created as the chapter's labs are verified
    ├── requirements.txt    # Pinned versions for that chapter
    ├── README.md           # How to run, expected output, cleanup
    └── *.py, infra/        # Lab code and Bicep templates
```

## Quick Start

```bash
python3 -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r labs/requirements.txt
cp labs/.env.example labs/.env                           # then fill in your endpoints
az login                                                 # DefaultAzureCredential picks this up
```

## Ground Rules

1. **Keyless first.** Labs authenticate with `DefaultAzureCredential` and Microsoft Entra ID role assignments. API keys
   appear only where a service or exercise explicitly requires them, and they are read from environment variables.
2. **Non-production subscription.** Labs create billable resources. Set a budget alert (Chapter 4) before you start.
3. **Clean up.** Every exercise ends with a cleanup section. Resources needed by later chapters are listed explicitly.
4. **Fictional data only.** Sample documents, emails, photos, and recordings belong to the fictional Tidewater Logistics.
   Do not upload real personal data to lab resources.

## Chapter Index

| Chapter | Lab focus |
|---|---|
| 1 | Task inventory, model-selection matrix, ADR |
| 2 | Foundry resource and project, deployments, first chat call, Bicep + GitHub Actions |
| 3 | Managed identities, RBAC, private endpoints, content filters |
| 4 | Capacity estimates, deployment types, cost model, budget alerts |
| 5 | Prompt templates, structured output with Pydantic, test harness |
| 6 | Document cracking, chunking, embeddings, hybrid index |
| 7 | RAG with citations and security trimming, troubleshooting |
| 8 | Evaluators, golden datasets, CI quality gates |
| 9–12 | Agent with tools, approvals, multi-agent orchestration, tracing |
| 13–16 | Image/video analysis, image generation, text analysis, speech |
| 17–18 | Document extraction pipeline, responsible-AI controls |
| 19 | Integrated capstone |
