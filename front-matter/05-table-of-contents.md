# Table of Contents

*Last updated: December 2026*

## Front Matter

- [Copyright](02-copyright.md)
- [Dedication](03-dedication.md)
- [Epigraph](04-epigraph.md)
- [List of Figures](06-list-of-figures.md)
- [List of Tables](07-list-of-tables.md)
- [Foreword](08-foreword.md)
- [Preface](09-preface.md)
- [Acknowledgements](10-acknowledgements.md)
- [About the Author](11-about-the-author.md)

## Part I — Design a Dependable AI Application

[Part I Introduction](../part-01-design/part-01-introduction.md)

**[Chapter 1: From Business Requirement to AI Architecture](../part-01-design/chapter-01/chapter-01.md)**

- 1.1 Mapping AI Capabilities to Business Needs
- 1.2 Azure Fundamentals for AI Engineers
- 1.3 Microsoft Foundry: The AI Development Platform
- 1.4 The Model Catalog and Deployment
- 1.5 Foundry Tools
- 1.6 Developer Tools and SDKs
- 1.7 Responsible AI Principles
- 1.8 From Requirements to Architecture: A Decision Framework
- [Exercises](../part-01-design/chapter-01/exercises.md) · [Review Questions](../part-01-design/chapter-01/review-questions.md)

**[Chapter 2: Establish the Azure and Microsoft Foundry Foundation](../part-01-design/chapter-02/chapter-02.md)**

- 2.1 The Foundry Resource Model
- 2.2 Provision with Infrastructure as Code
- 2.3 Choose Deployment Types and Configure Model Deployments
- 2.4 Connect an Application to a Foundry Project
- 2.5 Automate with CI/CD
- [Exercises](../part-01-design/chapter-02/exercises.md) · [Review Questions](../part-01-design/chapter-02/review-questions.md)

**[Chapter 3: Secure Access, Data, and Actions](../part-01-design/chapter-03/chapter-03.md)**

- 3.1 Identity First: Managed Identities and Keyless Access
- 3.2 Least-Privilege Role Design
- 3.3 Private Networking and Network Isolation
- 3.4 Protecting Data and Secrets
- 3.5 Constraining Agent Actions
- [Exercises](../part-01-design/chapter-03/exercises.md) · [Review Questions](../part-01-design/chapter-03/review-questions.md)

**[Chapter 4: Plan Capacity, Deployment, and Operating Costs](../part-01-design/chapter-04/chapter-04.md)**

- 4.1 Understand Quotas and Rate Limits
- 4.2 Handle Throttling Gracefully
- 4.3 Choose a Deployment Strategy for Cost and Throughput
- 4.4 Estimate and Control Operating Costs
- 4.5 Scale Agents and Supporting Services
- [Exercises](../part-01-design/chapter-04/exercises.md) · [Review Questions](../part-01-design/chapter-04/review-questions.md)

## Part II — Build Grounded Generative Applications

[Part II Introduction](../part-02-generative/part-02-introduction.md)

**[Chapter 5: Engineer Prompts and Structured Responses](../part-02-generative/chapter-05/chapter-05.md)**

- 5.1 Anatomy of an Effective Prompt
- 5.2 Prompting Techniques and When to Use Them
- 5.3 Tune Generation Parameters
- 5.4 Structured Outputs and Schema Validation
- 5.5 Reflection, Self-Critique, and Prompt Versioning
- [Exercises](../part-02-generative/chapter-05/exercises.md) · [Review Questions](../part-02-generative/chapter-05/review-questions.md)

**[Chapter 6: Prepare Information for Retrieval](../part-02-generative/chapter-06/chapter-06.md)**

- 6.1 Choose a Retrieval Strategy
- 6.2 Design the Index Schema
- 6.3 Extract, Chunk, and Embed Content
- 6.4 Enrich Content with Skills
- 6.5 Monitor Ingestion Quality and Index Health
- [Exercises](../part-02-generative/chapter-06/exercises.md) · [Review Questions](../part-02-generative/chapter-06/review-questions.md)

**[Chapter 7: Build and Troubleshoot Retrieval-Augmented Generation](../part-02-generative/chapter-07/chapter-07.md)**

- 7.1 The RAG Request Lifecycle
- 7.2 Retrieval Modes and Relevance Tuning
- 7.3 Grounded Generation with Citations
- 7.4 Retrieval as an Agent Tool
- 7.5 A Troubleshooting Playbook for RAG
- [Exercises](../part-02-generative/chapter-07/exercises.md) · [Review Questions](../part-02-generative/chapter-07/review-questions.md)

**[Chapter 8: Evaluate and Improve Application Quality](../part-02-generative/chapter-08/chapter-08.md)**

- 8.1 Design an Evaluation Strategy
- 8.2 Build Evaluation Datasets
- 8.3 Quality Evaluators and Fabrication Detection
- 8.4 Safety and Risk Evaluation
- 8.5 Close the Loop: From Results to Improvements
- [Exercises](../part-02-generative/chapter-08/exercises.md) · [Review Questions](../part-02-generative/chapter-08/review-questions.md)

## Part III — Develop Controlled Agent Workflows

[Part III Introduction](../part-03-agents/part-03-introduction.md)

**[Chapter 9: Give an Agent a Role, Tools, and Boundaries](../part-03-agents/chapter-09/chapter-09.md)**

- 9.1 What Makes an Agent Different
- 9.2 Role, Goals, and Instructions
- 9.3 Conversation State and Memory
- 9.4 Design and Integrate Tools
- 9.5 Boundaries and Tool-Access Controls
- [Exercises](../part-03-agents/chapter-09/exercises.md) · [Review Questions](../part-03-agents/chapter-09/review-questions.md)

**[Chapter 10: Add Approvals and Reliable Execution](../part-03-agents/chapter-10/chapter-10.md)**

- 10.1 Risk-Based Oversight Modes
- 10.2 Implement Approval Workflows
- 10.3 Reliable Execution Patterns
- 10.4 Provenance, Audit, and Accountability
- [Exercises](../part-03-agents/chapter-10/exercises.md) · [Review Questions](../part-03-agents/chapter-10/review-questions.md)

**[Chapter 11: Orchestrate Multiple Agents and Models](../part-03-agents/chapter-11/chapter-11.md)**

- 11.1 When to Use Multiple Agents
- 11.2 Orchestration Patterns
- 11.3 Implement Connected Agents and Workflows
- 11.4 Model Routing and Hybrid LLM–Rules Flows
- [Exercises](../part-03-agents/chapter-11/exercises.md) · [Review Questions](../part-03-agents/chapter-11/review-questions.md)

**[Chapter 12: Observe and Diagnose Deployed Agents](../part-03-agents/chapter-12/chapter-12.md)**

- 12.1 Tracing Fundamentals
- 12.2 Token Analytics and Latency Breakdown
- 12.3 Monitoring Quality, Safety, and Drift
- 12.4 Evaluate Agent Behaviour
- 12.5 Error Analysis in Practice
- [Exercises](../part-03-agents/chapter-12/exercises.md) · [Review Questions](../part-03-agents/chapter-12/review-questions.md)

## Part IV — Work with Images, Video, Text, and Speech

[Part IV Introduction](../part-04-multimodal/part-04-introduction.md)

**[Chapter 13: Understand Images and Video](../part-04-multimodal/chapter-13/chapter-13.md)**

- 13.1 Multimodal Models for Visual Understanding
- 13.2 Captions, Alt Text, and Accessible Descriptions
- 13.3 Visual Question Answering and Grounding
- 13.4 Content Understanding for Images and Video
- 13.5 Designing Robust Vision Workflows
- [Exercises](../part-04-multimodal/chapter-13/exercises.md) · [Review Questions](../part-04-multimodal/chapter-13/review-questions.md)

**[Chapter 14: Generate and Edit Visual Content Responsibly](../part-04-multimodal/chapter-14/chapter-14.md)**

- 14.1 Text-to-Image and Reference-Guided Generation
- 14.2 Editing with Inpainting and Masks
- 14.3 Video Generation and Editing
- 14.4 Safety Filters and Injection Defences for Visual Content
- 14.5 Visual Policy Enforcement and Provenance
- [Exercises](../part-04-multimodal/chapter-14/exercises.md) · [Review Questions](../part-04-multimodal/chapter-14/review-questions.md)

**[Chapter 15: Extract Meaning from Text](../part-04-multimodal/chapter-15/chapter-15.md)**

- 15.1 Choosing Between LLMs and Prebuilt Language Capabilities
- 15.2 Entity, Topic, and Structured Extraction
- 15.3 Sentiment, Tone, Safety, and Sensitive Content
- 15.4 Translation Strategies
- 15.5 Domain Customisation
- [Exercises](../part-04-multimodal/chapter-15/exercises.md) · [Review Questions](../part-04-multimodal/chapter-15/review-questions.md)

**[Chapter 16: Add Speech and Audio Interactions](../part-04-multimodal/chapter-16/chapter-16.md)**

- 16.1 Speech-to-Text Fundamentals
- 16.2 Text-to-Speech and Voice Design
- 16.3 Real-Time Voice Agents
- 16.4 Custom Speech and Domain Vocabulary
- 16.5 Audio Reasoning and Speech Translation
- [Exercises](../part-04-multimodal/chapter-16/exercises.md) · [Review Questions](../part-04-multimodal/chapter-16/review-questions.md)

## Part V — Extract Information and Govern the Complete System

[Part V Introduction](../part-05-extraction/part-05-introduction.md)

**[Chapter 17: Turn Documents into Usable Information](../part-05-extraction/chapter-17/chapter-17.md)**

- 17.1 Document Processing Building Blocks
- 17.2 Content Understanding Analyzers
- 17.3 Choosing the Right Document Service
- 17.4 Feeding Agents and RAG
- 17.5 Validation and Human Review
- [Exercises](../part-05-extraction/chapter-17/exercises.md) · [Review Questions](../part-05-extraction/chapter-17/review-questions.md)

**[Chapter 18: Apply Responsible AI Throughout the Lifecycle](../part-05-extraction/chapter-18/chapter-18.md)**

- 18.1 Principles to Practice
- 18.2 Guardrails and Content Filtering
- 18.3 Evaluation, Explanation, and Transparency
- 18.4 Auditing and Provenance
- 18.5 Governing Agents Over Time
- [Exercises](../part-05-extraction/chapter-18/exercises.md) · [Review Questions](../part-05-extraction/chapter-18/review-questions.md)

## Part VI — Prepare for the Exam

[Part VI Introduction](../part-06-exam-prep/part-06-introduction.md)

**[Chapter 19: Complete the Capstone](../part-06-exam-prep/chapter-19/chapter-19.md)**

- 19.1 Capstone Requirements and Acceptance Criteria
- 19.2 Reference Architecture
- 19.3 Build and Integrate
- 19.4 Deploy, Evaluate, and Operate
- 19.5 Present the Solution
- [Exercises](../part-06-exam-prep/chapter-19/exercises.md)

**[Chapter 20: Make Architecture Decisions Under Constraints](../part-06-exam-prep/chapter-20/chapter-20.md)**

- 20.1 A Method for Scenario Questions
- 20.2 Decisive Constraints
- 20.3 Distractor Patterns
- 20.4 Case Studies
- [Exercises](../part-06-exam-prep/chapter-20/exercises.md) · [Review Questions](../part-06-exam-prep/chapter-20/review-questions.md)

**[Chapter 21: Practice Assessment and Remediation](../part-06-exam-prep/chapter-21/chapter-21.md)**

- 21.1 Exam Format and Logistics
- 21.2 Time Management and Question Strategy
- 21.3 Using Official Practice Resources
- 21.4 Taking the Practice Assessment
- 21.5 Remediation Planning
- [Exercises](../part-06-exam-prep/chapter-21/exercises.md)

**[Chapter 22: Final Review](../part-06-exam-prep/chapter-22/chapter-22.md)**

- 22.1 Plan and Manage an Azure AI Solution — Review
- 22.2 Implement Generative AI and Agentic Solutions — Review
- 22.3 Implement Computer Vision Solutions — Review
- 22.4 Implement Text Analysis Solutions — Review
- 22.5 Implement Information Extraction Solutions — Review

## Back Matter

- [Appendix A: Exam-Objective Coverage Map](../back-matter/appendix-a-exam-coverage.md)
- [Appendix B: Python and Azure Prerequisites](../back-matter/appendix-b-prerequisites.md)
- [Appendix C: Lab Setup, Troubleshooting, and Cleanup](../back-matter/appendix-c-lab-operations.md)
- [Appendix D: Glossary](../back-matter/appendix-d-glossary.md)
- [Appendix E: Official Resources (Annotated)](../back-matter/appendix-e-resources.md)
- [Appendix F: Rights and Attribution Register](../back-matter/appendix-f-rights.md)
- [Appendix G: Tested Versions and Verification Dates](../back-matter/appendix-g-versions.md)
- [Bibliography](../back-matter/bibliography.md)
- [Index](../back-matter/index.md)
- [Colophon](../back-matter/colophon.md)
