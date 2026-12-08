---
chapter: 13
title: "Understand Images and Video"
part: "Part IV — Work with Images, Video, Text, and Speech"
exam_domains: ['Implement computer vision solutions (10–15%)']
last_updated: "December 2026"
skills_baseline: "April 16, 2026"
---

# Chapter 13: Understand Images and Video

> **Exam domain(s):** Implement computer vision solutions (10–15%)  
> **Skills baseline:** Microsoft AI-103 skills measured as of April 16, 2026  
> **Last updated:** December 2026

Much of the world's operational information is visual: photos of damaged goods, warehouse camera feeds, scanned labels, and instructional videos. This chapter teaches you to extract meaning from images and video using multimodal models and Azure Content Understanding in Foundry Tools. You will generate captions and accessible descriptions, answer questions grounded in visual evidence, detect objects and regions, and analyse video segments.

## Learning Objectives

By the end of this chapter, you will be able to:

1. Analyse visual context with multimodal models and control caption length and detail.
2. Generate alt text and extended descriptions aligned with accessibility guidelines.
3. Implement visual question answering grounded in image evidence.
4. Configure Content Understanding analyzers for visual characteristics, objects, and regions.
5. Process and interpret video segments with single-task and pro-mode pipelines.

## Exam Objectives in Focus

This chapter supports the following areas of the published skills outline (paraphrased; always confirm against the current official study guide):

- Analysing visual context with multimodal models
- Producing concise or detailed captions for one or more images
- Question answering grounded in visual evidence
- Generating alt text and extended descriptions aligned to accessibility guidelines
- Configuring Content Understanding to extract visual characteristics; single-task and pro-mode pipelines
- Video analysis and identification of objects, components, or regions

## What You Will Build

Customers upload photos of damaged parcels when opening claims, and Tidewater's warehouses record short videos of loading procedures. You will build a damage-assessment service that captions photos, answers questions such as "Is the outer packaging punctured?", produces accessible alt text for the claims portal, and a video pipeline that segments loading videos and flags unsafe stacking.

![Figure 13.1: Image analysis pipeline for parcel damage claims](images/fig-13-1-damage-assessment.svg)

*Figure 13.1: Image analysis pipeline for parcel damage claims*

## 13.1 Multimodal Models for Visual Understanding

This section shows how to send images to multimodal chat models—by URL or base64—alongside text instructions, and how image resolution and detail settings affect cost and accuracy.

You will compare multimodal LLMs with specialised vision capabilities and learn when each is appropriate.

## 13.2 Captions, Alt Text, and Accessible Descriptions

Here you design prompts that produce concise captions, detailed descriptions, and alt text that follows accessibility practice: describe purpose and content, avoid redundancy, and keep alt text short while offering longer descriptions separately.

You will handle multiple images in one request and generate comparative descriptions.

![Figure 13.2: Video analysis with Content Understanding](images/fig-13-2-video-analysis.svg)

*Figure 13.2: Video analysis with Content Understanding*

## 13.3 Visual Question Answering and Grounding

This section builds question answering that cites visual evidence—regions or features—and refuses when the image does not contain enough information.

You will combine visual answers with structured outputs so downstream systems receive damage category, severity, and confidence.

## 13.4 Content Understanding for Images and Video

Azure Content Understanding provides analyzers that extract fields and characteristics from visual content. This section configures image and video analyzers, compares single-task and pro-mode pipelines, and defines custom fields.

You will process video into segments with descriptions and timestamps and identify objects or regions within frames.

## 13.5 Designing Robust Vision Workflows

The final section covers image preprocessing, handling low-quality inputs, batching, latency, and cost control.

You will also preview the responsible-AI controls for visual content that Chapter 14 covers in depth, including prompt injection through text embedded in images.

## Exam Tips

> **Tip:** Alt text should be concise and describe purpose; long descriptions belong in an extended description, not the alt attribute.

> **Tip:** Know when to use a multimodal chat model (flexible reasoning) versus Content Understanding analyzers (structured, repeatable extraction).

## Key Takeaways

- Multimodal models combine image and text inputs for flexible visual reasoning.
- Control caption length and detail through instructions and output schemas.
- Accessible descriptions separate short alt text from extended descriptions.
- Content Understanding offers structured, repeatable analysis of images and video.
- Robust vision workflows handle poor-quality inputs and treat embedded text as untrusted.

## Further Reading

- [Use vision-enabled chat models](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/gpt-with-vision)
- [Azure Content Understanding in Foundry Tools](https://learn.microsoft.com/azure/ai-services/content-understanding/overview)
- [W3C WAI: Images tutorial](https://www.w3.org/WAI/tutorials/images/)

---

*Draft status: the structure, objectives, and section summaries of this chapter are complete. Full prose, Python listings, and screenshots are written progressively and verified against the service versions in Appendix G. Last updated December 2026.*

**Next:** Chapter 14 generates and edits visual content and adds responsible-AI controls for images and video.
