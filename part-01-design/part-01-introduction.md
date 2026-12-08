# Part I — Design a Dependable AI Application

> **Primary exam domain(s):** Plan and manage an Azure AI solution (25–30%)  
> **Last updated:** December 2026

![Part I opener](../assets/images/parts/part-01-opener.svg)

## What This Part Covers

Part I lays the foundation on which every later chapter builds. Before writing prompts or creating agents, a professional AI engineer must understand the business problem, choose the right models and services, create a repeatable environment, secure it, and plan for capacity and cost. These activities map primarily to the exam's *Plan and manage an Azure AI solution* domain, which accounts for roughly a quarter of the exam.

## How the Chapters Connect

**Chapter 1** turns a vague business request into a task inventory, a model-selection matrix, and a reference architecture. **Chapter 2** makes that architecture real with a Foundry resource, a project, model deployments, and a CI/CD pipeline. **Chapter 3** secures the environment with managed identities, least-privilege roles, private networking, and constraints on agent actions. **Chapter 4** ensures the solution can scale predictably by planning quotas, handling throttling, and modelling costs. By the end of Part I you will have a secured, automated Tidewater Logistics development environment that every later lab reuses.

## Chapters in This Part

| Chapter | Title | Focus |
|---|---|---|
| 1 | [From Business Requirement to AI Architecture](chapter-01/chapter-01.md) | Map business needs to the five AI capability areas: generative AI and agents, natural language processing, speech, computer vision, and information extraction. |
| 2 | [Establish the Azure and Microsoft Foundry Foundation](chapter-02/chapter-02.md) | Explain the relationship between subscriptions, resource groups, Foundry resources, projects, and connected resources. |
| 3 | [Secure Access, Data, and Actions](chapter-03/chapter-03.md) | Configure managed identities and keyless credentials for applications, agents, and connected services. |
| 4 | [Plan Capacity, Deployment, and Operating Costs](chapter-04/chapter-04.md) | Explain quotas, rate limits, and the relationship between tokens per minute and requests per minute. |

## Before You Begin

- Complete the prerequisites in Appendix B and the lab setup in Appendix C.
- Keep your Tidewater Logistics lab environment from previous parts; each part builds on the last.
- Review the tested versions in Appendix G—cloud services change frequently, and screenshots or parameter names may differ slightly from what you see.
