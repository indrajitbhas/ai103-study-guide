---
chapter: 2
title: "Establish the Azure and Microsoft Foundry Foundation"
part: "Part I — Design a Dependable AI Application"
exam_domains: ['Plan and manage an Azure AI solution (25–30%)', 'Implement generative AI and agentic solutions (30–35%)']
last_updated: "December 2026"
skills_baseline: "April 16, 2026"
---

# Chapter 2: Establish the Azure and Microsoft Foundry Foundation

> **Exam domain(s):** Plan and manage an Azure AI solution (25–30%); Implement generative AI and agentic solutions (30–35%)  
> **Skills baseline:** Microsoft AI-103 skills measured as of April 16, 2026  
> **Last updated:** December 2026

With an architecture on paper, you now need a place for it to live. This chapter walks through the Azure and Microsoft Foundry building blocks—subscriptions, resource groups, the Foundry resource, projects, connections, and model deployments—and shows how to create them repeatably with infrastructure as code. You will also connect a Python application to a Foundry project and wire the project into a CI/CD pipeline so that changes to prompts, evaluations, and deployments are reviewed and automated like any other code.

## Learning Objectives

By the end of this chapter, you will be able to:

1. Explain the relationship between subscriptions, resource groups, Foundry resources, projects, and connected resources.
2. Provision a Foundry project and model deployment using Bicep or the Azure Developer CLI.
3. Choose between deployment types (standard, global, data zone, provisioned) based on requirements.
4. Configure a Python application to connect to a Foundry project using keyless authentication.
5. Integrate Foundry project changes into a CI/CD pipeline with automated checks.

## Exam Objectives in Focus

This chapter supports the following areas of the published skills outline (paraphrased; always confirm against the current official study guide):

- Designing Azure infrastructure for AI apps and agent-based solutions
- Choosing deployment options and configuring model and agent deployments
- Integrating Foundry projects with CI/CD pipelines
- Configuring an application to connect to a Foundry project

## What You Will Build

You will create the Tidewater development environment: a resource group, a Foundry resource with a project, a chat model deployment, an embedding model deployment, and connections to Azure AI Search and Azure Storage. You will then write a small Python script that authenticates with `DefaultAzureCredential`, discovers the project's endpoint, and sends a first chat completion. Finally, you will add a GitHub Actions workflow that validates the infrastructure template on every pull request.

![Figure 2.1: Layers of the Azure and Microsoft Foundry resource hierarchy](images/fig-02-1-foundry-resource-model.svg)

*Figure 2.1: Layers of the Azure and Microsoft Foundry resource hierarchy*

## 2.1 The Foundry Resource Model

This section explains how a Foundry resource acts as the top-level container for models, agents, and tools, and how projects provide isolated workspaces for teams and applications. You will learn which settings live at the resource level (networking, encryption, quotas) and which live at the project level (agents, evaluations, connections, files).

We also explain connected resources such as Azure AI Search, Storage, Key Vault, and Application Insights, and why the choice of shared versus project-scoped connections affects security and cost attribution.

## 2.2 Provision with Infrastructure as Code

Clicking through the portal is fine for exploration but not for production. This section introduces a Bicep template and an Azure Developer CLI (`azd`) layout that create the full Tidewater environment in a few minutes and tear it down just as quickly. Parameter files separate development, test, and production values.

You will learn naming conventions, tagging for cost allocation, and how to make templates idempotent so that repeated deployments converge on the same state instead of creating duplicates.

![Figure 2.2: A CI/CD pipeline that gates deployment on evaluation results](images/fig-02-2-cicd-pipeline.svg)

*Figure 2.2: A CI/CD pipeline that gates deployment on evaluation results*

## 2.3 Choose Deployment Types and Configure Model Deployments

Foundry offers several deployment types with different data-residency, throughput, and pricing characteristics. This section compares standard, global standard, data zone, global batch, and provisioned throughput deployments, and shows how to select a model version, set an upgrade policy, and allocate tokens-per-minute capacity.

You will also configure agent deployments and understand how an agent references a model deployment by name, which allows you to swap or upgrade models without rewriting application code.

## 2.4 Connect an Application to a Foundry Project

Here you write the first Python code of the book. Using the Azure Identity library and the Foundry project client, the application authenticates without API keys, reads the project endpoint from configuration, and obtains a client for chat completions or agents.

The section emphasises configuration hygiene: environment variables for endpoints, no secrets in source control, and a single settings module that every later lab reuses. It also covers common connection errors and how to read them.

## 2.5 Automate with CI/CD

The final section shows how to treat prompts, evaluation datasets, agent definitions, and infrastructure as versioned artifacts. A GitHub Actions workflow lints the Bicep template, runs unit tests, executes a small evaluation, and deploys to a test project using workload identity federation.

You will learn promotion strategies between environments and how to gate a production deployment on evaluation thresholds, a pattern revisited in Chapter 8.

## Exam Tips

> **Tip:** Know the difference between a Foundry resource (top-level, holds networking and quotas) and a project (team workspace for agents, evaluations, and files).

> **Tip:** Data-residency requirements in a scenario often point to a data zone or regional deployment type rather than a global one.

## Key Takeaways

- A Foundry resource holds shared configuration; projects provide isolated workspaces for applications and teams.
- Infrastructure as code makes environments repeatable, reviewable, and easy to clean up.
- Deployment type determines data processing location, throughput guarantees, and pricing model.
- Applications should connect with Microsoft Entra ID and `DefaultAzureCredential`, not API keys.
- Prompts, evaluations, and agent definitions belong in source control and CI/CD like any other code.

## Further Reading

- [Microsoft Foundry: create a project](https://learn.microsoft.com/azure/ai-foundry/how-to/create-projects)
- [Deployment types for Foundry Models](https://learn.microsoft.com/azure/ai-foundry/foundry-models/concepts/deployment-types)
- [Azure Developer CLI documentation](https://learn.microsoft.com/azure/developer/azure-developer-cli/)

---

*Draft status: the structure, objectives, and section summaries of this chapter are complete. Full prose, Python listings, and screenshots are written progressively and verified against the service versions in Appendix G. Last updated December 2026.*

**Next:** Chapter 3 locks the environment down with identities, roles, private networking, and controlled agent actions.
