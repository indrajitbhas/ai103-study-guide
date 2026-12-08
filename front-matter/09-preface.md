# Preface

> **Last updated: December 2026** · Based on the AI-103 skills measured as of **April 16, 2026**.

## Why This Book Exists

Generative AI on Azure has moved faster than any technology I have worked with in two decades of software engineering. In a
single year, services are renamed, SDKs reach new major versions, agent frameworks appear, and best practices are rewritten.
The Microsoft AI-103 exam, *Developing AI Apps and Agents on Azure*, reflects this reality: it expects you to plan, build,
secure, evaluate, and operate AI applications and agents with Microsoft Foundry—not merely to recall feature lists.

I wrote this book because I wanted a study guide that teaches the way the job is actually done: start from a business
requirement, design an architecture, build it in Python, measure it, and govern it. Exam preparation is the outcome, not the
method.

## Who This Book Is For

This book is for software developers, AI engineers, solution architects, and technical leads who:

- want to pass the AI-103 exam and earn the Azure AI Apps and Agents Developer Associate certification;
- build or plan to build generative AI applications and agents on Azure;
- are comfortable reading and writing Python and have basic familiarity with cloud concepts.

You do not need a background in data science or machine learning. Appendix B lists the Python and Azure skills you should have
before starting and points to resources for filling any gaps.

## How This Book Is Organised

The book follows the life of a single fictional company, **Tidewater Logistics**, as it builds an AI assistant for customer
support, claims, and warehouse operations. Its six parts mirror both the exam domains and the order in which a real project
unfolds:

1. **Part I — Design a Dependable AI Application** (Chapters 1–4): requirements, architecture, environment, security, capacity, and cost.
2. **Part II — Build Grounded Generative Applications** (Chapters 5–8): prompts, structured outputs, retrieval, RAG, and evaluation.
3. **Part III — Develop Controlled Agent Workflows** (Chapters 9–12): agents, tools, approvals, orchestration, and observability.
4. **Part IV — Work with Images, Video, Text, and Speech** (Chapters 13–16): multimodal understanding, generation, language, and voice.
5. **Part V — Extract Information and Govern the Complete System** (Chapters 17–18): document intelligence and responsible AI.
6. **Part VI — Prepare for the Exam** (Chapters 19–22): capstone, scenario reasoning, practice assessment, and final review.

Appendix A maps every exam skill area to the chapters and labs that cover it.

## How to Use This Book

Every chapter follows the same pattern so you always know where you are:

- **Learning Objectives** and **Exam Objectives in Focus** tell you what you will be able to do and how it relates to the exam.
- **What You Will Build** describes the chapter's practical outcome in the Tidewater scenario.
- Numbered sections explain concepts, decisions, and trade-offs, with original diagrams.
- **Exam Tips** highlight distinctions that scenario questions frequently test.
- **Key Takeaways** and **Further Reading** consolidate and extend the material.
- **Exercises** provide step-by-step Python labs with expected results and cleanup instructions.
- **Review Questions** offer five original multiple-choice questions with explained answers.

If you are new to Azure AI, read the book in order. If you are experienced, use Appendix A and the Chapter 21 practice
assessment to locate gaps, then jump to the relevant chapters.

## Conventions Used in This Book

- `Monospace` text indicates code, commands, file names, environment variables, and API parameters.
- **Bold** text introduces key terms that also appear in the Appendix D glossary.
- > **Tip** blocks highlight exam-relevant distinctions.
- Lab code uses Python 3.11 or later and keyless authentication with Microsoft Entra ID through `DefaultAzureCredential`.
- Cost-bearing steps are flagged, and every exercise ends with cleanup instructions.

## Keeping Up with a Moving Target

Because both the exam and Azure services change continuously, this book is maintained as a living publication:

- The **"Last updated"** date appears on the copyright page, in this preface, and at the top of every chapter.
- The **CHANGELOG** in the companion repository records every revision, including which exam-objective changes it reflects.
- **Appendix G** lists the SDK and service versions used to verify the labs, with verification dates.
- When the official skills outline changes, chapters are reviewed and the update date is advanced. Kindle readers receive
  updated editions through Amazon's content-update process.

Before booking your exam, compare the skills baseline above with the current official study guide. If they differ, check the
repository for an updated edition or errata.

## Companion Repository and Feedback

Lab files, templates, diagrams, and errata are available at **https://github.com/indrajitbhas/ai103-study-guide**. If you find
an error, a broken link, or a lab step that no longer works because a service changed, please open an issue. Reader feedback is
the fastest way to keep a book like this accurate.

Thank you for choosing this book. I hope it helps you pass the exam—and, more importantly, build AI systems that people can
trust.

*Indrajit Bhaskaran*
*Bangalore, India — December 2026*
