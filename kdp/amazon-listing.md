# Amazon KDP Listing Kit

> **Last updated:** December 2026 · Source of truth for metadata values: `book.yaml`.
> Re-check Amazon KDP's current content guidelines, category list, and pricing rules before each upload.

## 1. Book Details Page

| KDP field | Value |
|---|---|
| Language | English |
| Book title | Developing AI Apps and Agents on Azure |
| Subtitle | An Independent AI-103 Study Guide with Python Labs and Practice Questions |
| Series | (none for the first edition) |
| Edition number | 1 |
| Author | Indrajit Bhaskaran |
| Contributors | (add technical reviewers and the foreword author once confirmed) |
| Publishing rights | I own the copyright and I hold the necessary publishing rights |
| Primary audience | Adults; no sexually explicit content |
| Reading age | 18+ |

> **Title compliance.** Amazon prohibits misleading metadata. The words "Independent" in the subtitle and the cover notice
> "Not affiliated with or endorsed by Microsoft" make clear the book is not official training material. Do not add terms
> such as "Official", "Microsoft Press", or "Exam Dumps" anywhere in the listing.

## 2. Description (HTML-ready, under 4,000 characters)

```html
<p><b>Build the skills Microsoft Exam AI-103 measures by building a real system.</b></p>
<p>This independent, hands-on study guide follows a single project from requirement to production. You design, secure,
and ship an AI platform for Tidewater Logistics, a fictional shipping company, using Microsoft Foundry, Azure AI Search,
and Azure AI services, all in Python.</p>
<p><b>What you will build</b></p>
<ul>
<li>A grounded retrieval-augmented support assistant with citations and security trimming</li>
<li>Controlled agents with tools, human approvals, and multi-agent orchestration</li>
<li>Computer-vision, text-analysis, and speech features</li>
<li>Document-extraction pipelines with confidence-based human review</li>
<li>Evaluation, observability, and responsible-AI controls that hold up in a design review</li>
</ul>
<p><b>Inside the book</b></p>
<ul>
<li>22 chapters mapped to the AI-103 skills measured as of April 16, 2026</li>
<li>Python labs with prerequisites, expected results, and cleanup steps</li>
<li>95 original review questions with full explanations</li>
<li>A capstone, architecture decision drills, a 20-question practice assessment, and a final review</li>
<li>An exam-coverage map, glossary, and version log so you know exactly what was verified and when</li>
</ul>
<p><i>Last updated December 2026. Not affiliated with, sponsored by, or endorsed by Microsoft. All questions are original
and do not reproduce exam content.</i></p>
```

## 3. Keywords (7 slots)

1. AI-103 exam study guide
2. Azure AI app and agent developer
3. Microsoft Foundry agents Python
4. retrieval augmented generation Azure AI Search
5. Azure OpenAI prompt engineering
6. Azure certification practice questions
7. generative AI developer handbook

Guidelines followed: no competitor author names, no claims like "best seller", no repetition of words already in the title,
and no quotation marks.

## 4. Categories (choose up to three)

- Computers & Technology › Certification › Microsoft
- Computers & Technology › Networking & Cloud Computing › Cloud Computing
- Computers & Technology › Computer Science › AI & Machine Learning

## 5. Print Edition Settings

| Setting | Value |
|---|---|
| Ink and paper | Black & white interior, white paper |
| Trim size | 7.5 × 9.25 in (19.05 × 23.5 cm) |
| Bleed | No bleed |
| Cover finish | Matte |
| Manuscript | `build/ai103-study-guide-interior.pdf` (fonts embedded) |
| Cover | Full wrap PDF assembled from `assets/images/cover/` at 300 DPI; spine width from KDP's calculator |
| ISBN | Free KDP ISBN or own ISBN (record in `book.yaml`) |

## 6. Kindle Edition Settings

| Setting | Value |
|---|---|
| Manuscript | `build/ai103-study-guide.epub` (check in Kindle Previewer on phone, tablet, and e-ink profiles) |
| Cover | `assets/images/cover/front-cover.png` exported as JPEG, 1600 × 2560 px, RGB |
| DRM | Off (readers often keep study guides across devices) |
| KDP Select | Optional; decide before launch because it requires eBook exclusivity |

## 7. Pre-Publication Checklist

- ☐ Final page count known; spine width recalculated and spine text fits (KDP requires at least 79 pages for spine text)
- ☐ Barcode area on back cover left clear (2.0 × 1.2 in)
- ☐ Copyright page shows the ISBN, edition, and **Last updated** date
- ☐ All figures have alt text; Kindle Previewer shows no layout warnings
- ☐ Foreword placeholder replaced; acknowledgements finalised
- ☐ AI-generated content disclosure answered accurately in KDP
- ☐ Technical review complete and Appendix G "Verified on" dates filled in
- ☐ Order a printed proof copy and review it before clicking Publish

## 8. Author Central Bio

Indrajit Bhaskaran is a Bangalore-based Principal Software Engineer with two decades in software and more than six years
leading product architecture and development. A full-stack engineer working across Python, C#/.NET, Angular, and React, he
now focuses on generative AI on Azure: agent workflows, retrieval-augmented generation, Azure AI Search, and prompt
engineering in Microsoft Foundry. He holds an MCA from Sikkim Manipal University and a degree in Graphic Design from the
Instituto de Diseño de Valencia, Venezuela. GitHub: github.com/indrajitbhas
