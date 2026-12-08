"""Writes front matter (static prose + generated TOC / figure and table lists)."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from render import write, LAST_UPDATED, SKILLS_BASELINE  # noqa: E402

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
FM = os.path.join(ROOT, "front-matter")
TOC = json.load(open(os.path.join(os.path.dirname(__file__), "toc.json")))

TITLE = "Developing AI Apps and Agents on Azure"
SUBTITLE = "An Independent AI-103 Study Guide with Python Labs and Practice Questions"
AUTHOR = "Indrajit Bhaskaran"
EDITION = "First Edition"
VERSION = "1.0.0-draft"

FILES = {}

FILES["00-half-title.md"] = f"""<div class="half-title">

# {TITLE}

</div>
"""

FILES["01-title-page.md"] = f"""<div class="title-page">

# {TITLE}

## {SUBTITLE}

### Microsoft Foundry · Azure AI Search · Foundry Agent Service · Content Understanding · Speech · Language

&nbsp;

**{AUTHOR}**

&nbsp;

{EDITION}

*Last updated: {LAST_UPDATED}*

*Aligned with the AI-103 skills measured as of {SKILLS_BASELINE}*

</div>
"""

FILES["02-copyright.md"] = f"""# Copyright

**{TITLE}: {SUBTITLE}**

Copyright © 2026 {AUTHOR}. All rights reserved.

{EDITION} · Manuscript version {VERSION}

> **Last updated: {LAST_UPDATED}.**
> This book is based on the Microsoft Exam AI-103 skills outline measured as of **{SKILLS_BASELINE}**. Cloud services,
> exam objectives, and product names change frequently. Each revision of this book records its update date here, in the
> Preface, and in the CHANGELOG. Always check the official study guide before your exam.

No part of this publication may be reproduced, stored in a retrieval system, or transmitted in any form or by any means—
electronic, mechanical, photocopying, recording, or otherwise—without the prior written permission of the author, except for
brief quotations embodied in critical articles or reviews. Source code listings and lab files are licensed separately under
the MIT License; see `LICENSE.md` in the companion repository.

**ISBN (paperback):** [ISBN-PLACEHOLDER — assign before publication]
**ISBN (hardcover):** [ISBN-PLACEHOLDER — optional]
**eBook:** Kindle edition (ASIN assigned by Amazon at publication)

Published by {AUTHOR}, Bangalore, India.
Companion repository: https://github.com/indrajitbhas/ai103-study-guide

## Independence and Trademark Notice

This is an **independent** study guide. It is not written, sponsored, endorsed, or approved by Microsoft Corporation, and the
author is not affiliated with Microsoft's certification program. Microsoft, Azure, Microsoft Foundry, Azure AI Foundry, Azure
AI Search, Azure OpenAI, Microsoft Entra, Visual Studio Code, and related names and logos are trademarks of the Microsoft group
of companies. All other trademarks are the property of their respective owners. Trademarked names are used in an editorial
fashion only, with no intention of infringement.

All practice and review questions are original works written by the author. They are not taken from, and do not reproduce,
any actual exam content. Using this book does not guarantee a passing score.

## Disclaimer

The information in this book is provided "as is" without warranty of any kind. While every precaution has been taken in its
preparation, the author shall have no liability to any person or entity for any loss or damage caused, or alleged to be
caused, directly or indirectly, by the instructions, code, or architecture guidance contained herein. Running the labs creates
billable Azure resources; you are responsible for monitoring and deleting them. Service names, SDK versions, portal screens,
quotas, regional availability, and prices may differ from those described. See Appendix G for tested versions and
verification dates.

Tidewater Logistics and all people, orders, and documents used in examples are fictional. Any resemblance to real
organisations or persons is coincidental.

## Revision Record

| Version | Date | Summary |
|---|---|---|
| {VERSION} | {LAST_UPDATED} | Initial manuscript structure, chapter outlines, labs, review questions, and figures. |

Cover design and all diagrams: {AUTHOR}.
"""

FILES["03-dedication.md"] = """<div class="dedication">

*To every engineer who learns in public, breaks things in a sandbox,*
*and still shows up the next morning to try again.*

*And to my family, for their patience with the long evenings this book required.*

</div>

<!-- Author note: personalise this dedication before publication if desired. -->
"""

FILES["04-epigraph.md"] = """<div class="epigraph">

> *"The best way to predict the future is to invent it."*
>
> — Alan Kay

&nbsp;

> *"Any sufficiently advanced technology is indistinguishable from magic."*
>
> — Arthur C. Clarke, *Profiles of the Future*

</div>

<!-- Rights note: short quotations used under fair-use/fair-dealing principles; see Appendix F. -->
"""


def toc_md():
    out = ["# Table of Contents", "", f"*Last updated: {LAST_UPDATED}*", "", "## Front Matter", "",
           "- [Copyright](02-copyright.md)", "- [Dedication](03-dedication.md)", "- [Epigraph](04-epigraph.md)",
           "- [List of Figures](06-list-of-figures.md)", "- [List of Tables](07-list-of-tables.md)",
           "- [Foreword](08-foreword.md)", "- [Preface](09-preface.md)", "- [Acknowledgements](10-acknowledgements.md)",
           "- [About the Author](11-about-the-author.md)", ""]
    for p in TOC["parts"]:
        out += [f"## Part {p['roman']} — {p['title']}", "",
                f"[Part {p['roman']} Introduction](../{p['dir']}/part-{p['num']:02d}-introduction.md)", ""]
        for c in p["chapters"]:
            base = f"../{p['dir']}/chapter-{c['num']:02d}"
            out.append(f"**[Chapter {c['num']}: {c['title']}]({base}/chapter-{c['num']:02d}.md)**")
            out.append("")
            for i, s in enumerate(c["sections"], 1):
                out.append(f"- {c['num']}.{i} {s}")
            extras = []
            if c["has_ex"]:
                extras.append(f"[Exercises]({base}/exercises.md)")
            if c["has_rq"]:
                extras.append(f"[Review Questions]({base}/review-questions.md)")
            if extras:
                out.append(f"- {' · '.join(extras)}")
            out.append("")
    out += ["## Back Matter", "",
            "- [Appendix A: Exam-Objective Coverage Map](../back-matter/appendix-a-exam-coverage.md)",
            "- [Appendix B: Python and Azure Prerequisites](../back-matter/appendix-b-prerequisites.md)",
            "- [Appendix C: Lab Setup, Troubleshooting, and Cleanup](../back-matter/appendix-c-lab-operations.md)",
            "- [Appendix D: Glossary](../back-matter/appendix-d-glossary.md)",
            "- [Appendix E: Official Resources (Annotated)](../back-matter/appendix-e-resources.md)",
            "- [Appendix F: Rights and Attribution Register](../back-matter/appendix-f-rights.md)",
            "- [Appendix G: Tested Versions and Verification Dates](../back-matter/appendix-g-versions.md)",
            "- [Bibliography](../back-matter/bibliography.md)", "- [Index](../back-matter/index.md)",
            "- [Colophon](../back-matter/colophon.md)", ""]
    return "\n".join(out)


def lof_md():
    out = ["# List of Figures", "", f"*Last updated: {LAST_UPDATED}. All figures are original diagrams created for this book.*", "",
           "| Figure | Caption | Chapter |", "|---|---|---|"]
    out += [f"| {fid} | {cap} | {ch} |" for fid, cap, ch in TOC["figures"]]
    out += ["", "| Figure | Caption | Location |", "|---|---|---|",
            "| Cover | Front cover artwork | assets/images/cover/front-cover.svg |"]
    out += [f"| Part {p['roman']} opener | {p['title']} | assets/images/parts/part-{p['num']:02d}-opener.svg |" for p in TOC["parts"]]
    out += ["", "*Screenshots of the Azure portal and Microsoft Foundry portal will be added progressively and listed here with their capture dates.*", ""]
    return "\n".join(out)


TABLES = [
("1.1", "AI capability areas and Tidewater examples", "Chapter 1", "Included"),
("1.2", "Levels of the Azure hierarchy", "Chapter 1", "Included"),
("1.3", "Model deployment types compared", "Chapter 1", "Included"),
("1.4", "Foundry Tools and when to use them", "Chapter 1", "Included"),
("1.5", "SDKs and APIs for Foundry development", "Chapter 1", "Included"),
("1.6", "Responsible AI principles in practice", "Chapter 1", "Included"),
("1.7", "Tidewater requirement-to-service map", "Chapter 1", "Included"),
("2.1", "Foundry deployment types compared", "Chapter 2", "Planned"), ("3.1", "Role matrix for developer, application, and agent personas", "Chapter 3", "Planned"),
("4.1", "Workload profiles and recommended deployment options", "Chapter 4", "Planned"), ("5.1", "Generation parameter profiles", "Chapter 5", "Planned"),
("6.1", "Index field attributes and their uses", "Chapter 6", "Planned"), ("7.1", "Retrieval modes compared", "Chapter 7", "Planned"),
("8.1", "Built-in evaluators and what they measure", "Chapter 8", "Planned"), ("9.1", "Agent tool types compared", "Chapter 9", "Planned"),
("10.1", "Action risk matrix and oversight modes", "Chapter 10", "Planned"), ("11.1", "Orchestration patterns compared", "Chapter 11", "Planned"),
("12.1", "Agent evaluators", "Chapter 12", "Planned"), ("13.1", "Multimodal models vs. Content Understanding", "Chapter 13", "Planned"),
("14.1", "Image and video generation controls", "Chapter 14", "Planned"), ("15.1", "Prebuilt language features vs. LLM prompting", "Chapter 15", "Planned"),
("16.1", "Speech capabilities and when to use them", "Chapter 16", "Planned"), ("17.1", "Document service selection guide", "Chapter 17", "Planned"),
("18.1", "Responsible AI principles mapped to controls", "Chapter 18", "Planned"), ("20.1", "Decisive constraints and the features they point to", "Chapter 20", "Planned"),
("21.1", "Practice assessment answer key", "Chapter 21", "Included"), ("21.2", "Score interpretation", "Chapter 21", "Included"),
("22.1", "Commonly confused pairs", "Chapter 22", "Included"), ("A.1", "Exam-objective coverage map", "Appendix A", "Included"),
("C.1", "Common lab errors and fixes", "Appendix C", "Included"), ("F.1", "Rights and attribution register", "Appendix F", "Included"),
("G.1", "Package and service baseline", "Appendix G", "Included"),
]


def lot_md():
    out = ["# List of Tables", "", f"*Last updated: {LAST_UPDATED}. Tables marked 'Planned' are written as chapters are completed.*", "",
           "| Table | Title | Location | Status |", "|---|---|---|---|"]
    out += [f"| {a} | {b} | {c} | {d} |" for a, b, c, d in TABLES]
    return "\n".join(out) + "\n"


FILES["05-table-of-contents.md"] = toc_md()
FILES["06-list-of-figures.md"] = lof_md()
FILES["07-list-of-tables.md"] = lot_md()

FILES["08-foreword.md"] = """# Foreword

> **Editorial note (remove before publication):** This foreword is a draft placeholder. Amazon readers value forewords from
> recognised practitioners, so invite a real colleague, peer, or community leader to write it, obtain their written
> permission, and replace this text and signature. If no foreword is secured, delete this file and its TOC entry.

A few years ago, building an "AI application" usually meant training a model, wrapping it in an API, and hoping the data in
production looked like the data in the notebook. Today the landscape is very different. Developers assemble solutions from
foundation models, retrieval systems, agents, and specialised services for vision, speech, language, and documents—and they
are expected to make those solutions secure, observable, affordable, and responsible from day one.

That shift is exactly what the AI-103 certification measures, and it is exactly what this book teaches. What I appreciate most
is that the author never treats the exam as an end in itself. Every chapter starts from a business need, builds something
real in Python, and then asks the harder questions: How will this fail? What will it cost? Who approves the actions an agent
takes? How will we know when quality drifts? Those are the questions that separate a demo from a system people can depend on.

The running Tidewater Logistics case study gives the book a narrative backbone. By the time you reach the capstone, you will
have built a grounded assistant, a set of governed agents, image and document pipelines, and a voice interface—and, more
importantly, you will understand why each design decision was made.

Use this book with a sandbox subscription open beside you. Do the labs. Answer the review questions honestly. And when the
exam is behind you, keep the book on your desk: the habits it teaches will serve you long after the certificate is framed.

*— [Foreword author name], [role and credentials]*
*[City], [Month Year]*
"""

FILES["09-preface.md"] = f"""# Preface

> **Last updated: {LAST_UPDATED}** · Based on the AI-103 skills measured as of **{SKILLS_BASELINE}**.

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
*Bangalore, India — {LAST_UPDATED}*
"""

FILES["10-acknowledgements.md"] = """# Acknowledgements

No technical book is written alone, even when only one name appears on the cover.

I am grateful to the engineers, architects, and product teams I have worked with over the past two decades. Their questions,
code reviews, and production incidents taught me most of what I know about building software that has to work on a Monday
morning. Many of the design habits in this book—writing down decisions, measuring before optimising, and treating security as
a first-class requirement—were learned alongside them.

Thank you to the Microsoft Learn documentation authors and the wider Azure AI community, whose openly published documentation,
samples, and discussions make independent study possible. Any errors in interpreting that material are mine alone.

Thank you to the technical reviewers and early readers who tested labs, challenged explanations, and pointed out where the
book assumed too much. *[Reviewer names to be added with their permission before publication.]*

Finally, thank you to my family for their patience, encouragement, and understanding throughout the many evenings and weekends
this book required.

*— Indrajit Bhaskaran*
"""

FILES["11-about-the-author.md"] = f"""# About the Author

![Author photo placeholder](../assets/images/author/author-photo-placeholder.svg)

**Indrajit Bhaskaran** is a Principal Software Engineer based in Bangalore, India, with more than six years of experience
providing technical leadership in product architecture, design, and development, and a software career that spans two decades
since 2005.

His full-stack experience covers Python and C#/.NET on the back end, Angular and React on the front end, and relational
databases such as MySQL and PostgreSQL. Over his career he has led the architecture of new enterprise software products,
coordinated feature delivery across multiple teams, ported products between technology stacks, integrated video-player
technologies for consumer-electronics research and development, improved internal web-analytics and online-payment
applications, and built reporting tools for market-research analysts.

His current focus is **generative AI on Azure**. He designs and develops agent workflows in Azure AI Foundry (now Microsoft
Foundry) that connect models to search and other tools, supports retrieval-augmented generation (RAG) solutions that ground AI
responses in relevant source content using Azure AI Search, and applies prompt-engineering techniques while evaluating outputs
for relevance, groundedness, and quality. This book distils that hands-on work into a structured path for developers preparing
for the AI-103 exam.

Indrajit holds a **Master of Computer Applications (MCA)** from Sikkim Manipal University, Bangalore, and a **Bachelor's degree
in Graphic Design** from the Instituto de Diseño de Valencia, Venezuela—a background that shows in the book's original
diagrams and visual explanations. His certifications include **CPSA Foundation Level (CPSA-F®)**, **Agile SAFe**, and **Zend PHP
Certified Engineer**.

He is a native Spanish speaker, fluent in English, and speaks intermediate Portuguese, which is one reason multilingual
scenarios feature prominently in this book.

- GitHub: [github.com/indrajitbhas](https://github.com/indrajitbhas)
- LinkedIn: [linkedin.com/in/indrajitbhaskaran](https://www.linkedin.com/in/indrajitbhaskaran)
- Companion repository: [github.com/indrajitbhas/ai103-study-guide](https://github.com/indrajitbhas/ai103-study-guide)

## Short Bio (for Amazon Author Central and the back cover)

Indrajit Bhaskaran is a Bangalore-based Principal Software Engineer with two decades in software and more than six years
leading product architecture and development. A full-stack engineer working across Python, C#/.NET, Angular, and React, he now
focuses on generative AI on Azure—agent workflows, retrieval-augmented generation, Azure AI Search, and prompt engineering in
Microsoft Foundry. He holds an MCA from Sikkim Manipal University and a degree in Graphic Design from the Instituto de Diseño de
Valencia, Venezuela.
"""


def main():
    for name, text in FILES.items():
        write(os.path.join(FM, name), text)
    print(f"front matter files: {len(FILES)}")


if __name__ == "__main__":
    main()
