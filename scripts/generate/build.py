"""Generates parts, chapters, figures, TOC and list of figures for the AI-103 book repository."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import render  # noqa: E402
import part1, part2, part3, part4, part5, part6  # noqa: E402

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

PARTS = [
dict(num=1, roman="I", dir="part-01-design", title="Design a Dependable AI Application", mod=part1,
     weight="Plan and manage an Azure AI solution (25–30%)",
     intro="""Part I lays the foundation on which every later chapter builds. Before writing prompts or creating agents, a
professional AI engineer must understand the business problem, choose the right models and services, create a repeatable
environment, secure it, and plan for capacity and cost. These activities map primarily to the exam's *Plan and manage an
Azure AI solution* domain, which accounts for roughly a quarter of the exam.""",
     flow="""**Chapter 1** turns a vague business request into a task inventory, a model-selection matrix, and a reference
architecture. **Chapter 2** makes that architecture real with a Foundry resource, a project, model deployments, and a CI/CD
pipeline. **Chapter 3** secures the environment with managed identities, least-privilege roles, private networking, and
constraints on agent actions. **Chapter 4** ensures the solution can scale predictably by planning quotas, handling throttling,
and modelling costs. By the end of Part I you will have a secured, automated Tidewater Logistics development environment
that every later lab reuses."""),
dict(num=2, roman="II", dir="part-02-generative", title="Build Grounded Generative Applications", mod=part2,
     weight="Implement generative AI and agentic solutions (30–35%); Implement information extraction solutions (10–15%)",
     intro="""Part II builds the first user-facing capability: a generative assistant that answers questions accurately using
Tidewater's own knowledge. You will learn to communicate precisely with models, prepare content for retrieval, combine retrieval
with generation, and prove quality with evaluations. These skills sit at the heart of the exam's largest domain and the
retrieval portion of information extraction.""",
     flow="""**Chapter 5** engineers prompts and structured outputs so the model behaves predictably. **Chapter 6** prepares
documents for retrieval with OCR, chunking, enrichment, embeddings, and a hybrid-ready index. **Chapter 7** connects retrieval
and generation into a cited, security-trimmed RAG application and teaches systematic troubleshooting. **Chapter 8** measures
quality and safety with evaluators and turns results into CI/CD gates. Each chapter's output feeds the next: prompts become the
grounding template, the index becomes the knowledge source, and the RAG app becomes the subject of evaluation."""),
dict(num=3, roman="III", dir="part-03-agents", title="Develop Controlled Agent Workflows", mod=part3,
     weight="Implement generative AI and agentic solutions (30–35%); Plan and manage an Azure AI solution (25–30%)",
     intro="""Part III moves from answering questions to taking actions. Agents choose tools, call APIs, and change records,
which makes control and visibility essential. You will build agents with Foundry Agent Service, add human approvals and
reliable execution, orchestrate several agents and models, and make them observable in production.""",
     flow="""**Chapter 9** gives an agent a role, tools, memory, and boundaries. **Chapter 10** adds approval workflows,
idempotency, and audit trails for consequential actions. **Chapter 11** splits work among specialised agents, routes across
models, and delegates exact logic to rules engines. **Chapter 12** instruments agents with tracing, token analytics, safety
signals, and agent evaluators so problems are found and fixed quickly. Together these chapters show how to give agents useful
autonomy without losing control."""),
dict(num=4, roman="IV", dir="part-04-multimodal", title="Work with Images, Video, Text, and Speech", mod=part4,
     weight="Implement computer vision solutions (10–15%); Implement text analysis solutions (10–15%)",
     intro="""Part IV extends the assistant beyond plain text chat. Real business processes involve damage photos, training
videos, multilingual emails, and phone calls. You will learn to understand and generate visual content responsibly, extract
meaning from text in several languages, and add voice interactions.""",
     flow="""**Chapter 13** analyses images and video with multimodal models and Content Understanding. **Chapter 14** generates
and edits images and video while enforcing safety, injection defences, and brand policies. **Chapter 15** extracts entities,
sentiment, and summaries, redacts personal data, and translates text. **Chapter 16** adds speech recognition, synthesis,
real-time voice agents, custom speech, and speech translation. Each modality is integrated back into the Tidewater agents as a
tool or front end."""),
dict(num=5, roman="V", dir="part-05-extraction", title="Extract Information and Govern the Complete System", mod=part5,
     weight="Implement information extraction solutions (10–15%); Plan and manage an Azure AI solution (25–30%)",
     intro="""Part V completes the technical picture and steps back to govern it. Documents are converted into structured,
grounded information for agents and RAG, and responsible-AI practices introduced throughout the book are consolidated into a
lifecycle governance model.""",
     flow="""**Chapter 17** builds multimodal document pipelines with OCR, layout analysis, field extraction, and Content
Understanding analyzers that output JSON and markdown. **Chapter 18** maps responsible-AI principles to controls at every
lifecycle stage—guardrails, evaluations, transparency, auditing, and agent governance—and produces the evidence a risk committee
needs."""),
dict(num=6, roman="VI", dir="part-06-exam-prep", title="Prepare for the Exam", mod=part6,
     weight="All skill areas",
     intro="""Part VI converts knowledge into exam readiness. You will integrate everything in a capstone project, practise the
architecture reasoning that scenario questions require, measure readiness with a practice assessment, and finish with a
condensed final review.""",
     flow="""**Chapter 19** is the capstone: an end-to-end claims and support platform that exercises all five domains.
**Chapter 20** teaches the READ method for analysing scenarios under constraints. **Chapter 21** explains the exam format,
provides a domain-weighted practice assessment, and builds a remediation plan. **Chapter 22** is a final review with decision
rules, commonly confused pairs, and an exam-day checklist."""),
]


def part_intro_md(p):
    chs = p["mod"].CHAPTERS
    lines = [f"# Part {p['roman']} — {p['title']}", "",
             f"> **Primary exam domain(s):** {p['weight']}  ", f"> **Last updated:** {render.LAST_UPDATED}", "",
             f"![Part {p['roman']} opener](../assets/images/parts/part-{p['num']:02d}-opener.svg)", "",
             "## What This Part Covers", "", " ".join(p["intro"].split()), "",
             "## How the Chapters Connect", "", " ".join(p["flow"].split()), "",
             "## Chapters in This Part", "", "| Chapter | Title | Focus |", "|---|---|---|"]
    for c in chs:
        lines.append(f"| {c['num']} | [{c['title']}](chapter-{c['num']:02d}/chapter-{c['num']:02d}.md) | {c['objectives'][0]} |")
    lines += ["", "## Before You Begin", "",
              "- Complete the prerequisites in Appendix B and the lab setup in Appendix C.",
              "- Keep your Tidewater Logistics lab environment from previous parts; each part builds on the last.",
              "- Review the tested versions in Appendix G—cloud services change frequently, and screenshots or parameter names may differ slightly from what you see.",
              ""]
    return "\n".join(lines)


def main():
    figures, toc = [], []
    for p in PARTS:
        render.write(os.path.join(ROOT, p["dir"], f"part-{p['num']:02d}-introduction.md"), part_intro_md(p))
        toc.append((p, []))
        for ch in p["mod"].CHAPTERS:
            figures += render.build_chapter(ROOT, p["dir"], f"Part {p['roman']} — {p['title']}", ch)
            toc[-1][1].append(ch)
    # Part opener graphics
    for p in PARTS:
        nodes = [f"Chapter {c['num']}: {c['title']}" for c in p["mod"].CHAPTERS]
        svg = render.svg_layers(p["title"], nodes, f"Part {p['roman']}")
        render.write(os.path.join(ROOT, "assets", "images", "parts", f"part-{p['num']:02d}-opener.svg"), svg)
    # Machine-readable outputs used by front matter generation
    import json
    with open(os.path.join(os.path.dirname(__file__), "toc.json"), "w") as fh:
        json.dump({"parts": [{"roman": p["roman"], "title": p["title"], "dir": p["dir"], "num": p["num"],
                              "chapters": [{"num": c["num"], "title": c["title"],
                                            "sections": [s[0] for s in c["sections"]],
                                            "domains": c["domains"], "exam_refs": c["exam_refs"],
                                            "has_ex": bool(c.get("exercises")), "has_rq": bool(c.get("questions"))}
                                           for c in chs]} for p, chs in toc],
                   "figures": figures}, fh, ensure_ascii=False, indent=1)
    print(f"chapters={sum(len(c) for _, c in toc)} figures={len(figures)}")


if __name__ == "__main__":
    main()
