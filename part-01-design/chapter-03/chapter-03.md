---
chapter: 3
title: "Secure Access, Data, and Actions"
part: "Part I — Design a Dependable AI Application"
exam_domains: ['Plan and manage an Azure AI solution (25–30%)']
last_updated: "December 2026"
skills_baseline: "April 16, 2026"
---

# Chapter 3: Secure Access, Data, and Actions

> **Exam domain(s):** Plan and manage an Azure AI solution (25–30%)  
> **Skills baseline:** Microsoft AI-103 skills measured as of April 16, 2026  
> **Last updated:** December 2026

AI applications combine three things attackers love: valuable data, powerful credentials, and the ability to take actions. This chapter shows you how to secure each of them. You will apply managed identities and keyless credentials, design least-privilege role assignments, restrict network paths with private endpoints, protect data at rest and in transit, and constrain what an agent is allowed to do on a user's behalf. Security is presented as an architecture property, not a checklist bolted on at the end.

## Learning Objectives

By the end of this chapter, you will be able to:

1. Configure managed identities and keyless credentials for applications, agents, and connected services.
2. Design least-privilege Azure RBAC role assignments for developers, applications, and agents.
3. Restrict network access with private endpoints, disabled public access, and approved outbound rules.
4. Apply data-protection controls such as customer-managed keys, document-level security, and secret management.
5. Constrain agent actions with tool-level permissions, scoped identities, and input validation.

## Exam Objectives in Focus

This chapter supports the following areas of the published skills outline (paraphrased; always confirm against the current official study guide):

- Configuring security, including managed identity, private networking, keyless credentials, and role policies
- Governing agent behaviour with constraints and tool-access controls

## What You Will Build

Tidewater's security team will not approve the assistant until it meets four conditions: no API keys anywhere, no public endpoints in production, customer data visible only to authorised staff, and agents that cannot issue refunds without approval. In this chapter you implement the first three conditions and prepare the fourth, which Chapter 10 completes with an approval workflow.

![Figure 3.1: Layered security controls for an AI application](images/fig-03-1-zero-trust-layers.svg)

*Figure 3.1: Layered security controls for an AI application*

## 3.1 Identity First: Managed Identities and Keyless Access

This section explains system-assigned versus user-assigned managed identities and when to use each. You will configure the Foundry resource, the application, and Azure AI Search to authenticate to one another with identities, and disable key-based authentication where the service supports it.

We walk through the credential chain used by `DefaultAzureCredential`, how it behaves on a developer workstation versus in Azure, and how to avoid surprises by choosing an explicit credential in production code.

## 3.2 Least-Privilege Role Design

Here you design role assignments for three personas—developer, application, and agent—using built-in roles for Foundry, Azure OpenAI, Azure AI Search, and Storage. You will learn the difference between control-plane roles that manage resources and data-plane roles that call models or read indexes.

The section includes a role matrix template and shows how to scope assignments to a project, a resource, or a single index to minimise blast radius.

![Figure 3.2: Keyless authentication from application to model and search](images/fig-03-2-identity-flow.svg)

*Figure 3.2: Keyless authentication from application to model and search*

## 3.3 Private Networking and Network Isolation

This section covers private endpoints, disabling public network access, managed virtual networks for agents, DNS configuration, and outbound access rules. You will understand which traffic flows stay on the Microsoft backbone and which require explicit approval.

We discuss the operational impact of network isolation on developer access, CI/CD runners, and portal features, and show patterns such as jump hosts and self-hosted runners that keep teams productive.

## 3.4 Protecting Data and Secrets

Data protection includes encryption with customer-managed keys, storing unavoidable secrets in Key Vault, and enforcing document-level access in retrieval so that users only see content they are entitled to. You will apply security filters in Azure AI Search and propagate user identity through the application.

The section also introduces data-classification thinking: which content may be sent to a model, which must be redacted first, and which should never leave its system of record.

## 3.5 Constraining Agent Actions

Agents call tools, and tools change the world. This section shows how to give each tool its own narrowly scoped identity, validate tool arguments before execution, and separate read tools from write tools. You will learn to treat model output as untrusted input, especially when it drives an action.

We introduce the threat of indirect prompt injection, where malicious instructions arrive inside retrieved documents, emails, or images, and outline the layered defences—content filtering, prompt shields, allow-lists, and human approval—that later chapters implement.

## Exam Tips

> **Tip:** Distinguish control-plane roles (manage the resource) from data-plane roles (call the model, query the index). Scenario questions often hinge on this.

> **Tip:** If a question asks how to remove secrets from code, managed identity plus Entra ID authentication is almost always the intended answer.

## Key Takeaways

- Prefer managed identities and Entra ID authentication; disable keys where possible.
- Assign the narrowest data-plane role at the narrowest scope that works.
- Private endpoints and disabled public access are the default for production AI workloads.
- Enforce document-level security in retrieval so the model never sees unauthorised content.
- Treat model output as untrusted input whenever it can trigger an action.

## Further Reading

- [Role-based access control for Microsoft Foundry](https://learn.microsoft.com/azure/ai-foundry/concepts/rbac-azure-ai-foundry)
- [Configure private link for Microsoft Foundry](https://learn.microsoft.com/azure/ai-foundry/how-to/configure-private-link)
- [Azure Identity client library for Python](https://learn.microsoft.com/python/api/overview/azure/identity-readme)

---

*Draft status: the structure, objectives, and section summaries of this chapter are complete. Full prose, Python listings, and screenshots are written progressively and verified against the service versions in Appendix G. Last updated December 2026.*

**Next:** Chapter 4 plans capacity, quotas, and costs so the secured environment can scale predictably.
