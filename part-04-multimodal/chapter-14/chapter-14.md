---
chapter: 14
title: "Generate and Edit Visual Content Responsibly"
part: "Part IV — Work with Images, Video, Text, and Speech"
exam_domains: ['Implement computer vision solutions (10–15%)']
last_updated: "December 2026"
skills_baseline: "April 16, 2026"
---

# Chapter 14: Generate and Edit Visual Content Responsibly

> **Exam domain(s):** Implement computer vision solutions (10–15%)  
> **Skills baseline:** Microsoft AI-103 skills measured as of April 16, 2026  
> **Last updated:** December 2026

Image and video generation open new possibilities for marketing, training, and product design—and new risks. This chapter covers generating images and videos from text and reference media, editing them with inpainting and masks, and applying the controls the platform provides. Equally, it covers responsible use: filtering unsafe visual content, detecting prompt injection hidden in images, and enforcing visual policies such as watermarks and brand rules.

## Learning Objectives

By the end of this chapter, you will be able to:

1. Generate images from text prompts and reference images and select appropriate generation controls.
2. Edit images with inpainting, masks, and prompt-driven modifications.
3. Generate and edit short videos from text and reference media.
4. Filter unsafe or disallowed visual content and detect injection via embedded text.
5. Enforce visual policy rules such as watermarking, prohibited symbols, and brand requirements.

## Exam Objectives in Focus

This chapter supports the following areas of the published skills outline (paraphrased; always confirm against the current official study guide):

- Generating images and videos from text prompts and reference media
- Configuring image-editing workflows including inpainting, masks, and prompt-driven edits
- Implementing workflows to edit generated videos and applying generation controls
- Filtering unsafe visual content and mitigating indirect prompt injection through embedded text
- Enforcing visual policy rules such as watermarks, prohibited symbols, and brand usage

## What You Will Build

Tidewater's training team wants illustrations of correct packing techniques and short safety videos, and the marketing team wants seasonal banners that follow the brand guide. You will build a generation service that produces and edits images and short clips, checks every output against content-safety and brand rules, records provenance, and rejects uploaded reference images that contain hidden instructions.

![Figure 14.1: Image generation with layered guardrails](images/fig-14-1-generation-guardrails.svg)

*Figure 14.1: Image generation with layered guardrails*

## 14.1 Text-to-Image and Reference-Guided Generation

This section uses image-generation models available in Foundry to create images from prompts, controlling size, quality, style, and number of outputs. You will use reference images to guide composition and consistency.

You will learn prompt patterns for technical illustrations versus marketing imagery and how to iterate efficiently.

## 14.2 Editing with Inpainting and Masks

Here you edit images by supplying a mask that marks the region to change and a prompt that describes the change. You will replace backgrounds, remove objects, and adjust details while preserving the rest of the image.

The section explains mask formats, transparency, and common pitfalls.

![Figure 14.2: Mask-based inpainting workflow](images/fig-14-2-inpainting.svg)

*Figure 14.2: Mask-based inpainting workflow*

## 14.3 Video Generation and Editing

This section generates short videos from text and reference images, configures duration and resolution, and runs asynchronous jobs. You will apply editing workflows such as extending or remixing generated clips.

You will consider cost, latency, and review processes for generated video.

## 14.4 Safety Filters and Injection Defences for Visual Content

Generated and uploaded images must be screened. This section applies content filters and Azure AI Content Safety image analysis, and detects text embedded in images that attempts to instruct a model (indirect prompt injection).

You will combine OCR, prompt shields, and instruction hierarchy to neutralise such attacks.

## 14.5 Visual Policy Enforcement and Provenance

This section enforces organisational policies: visible watermarks or content credentials, logo and colour usage, and detection of prohibited symbols. You will record provenance metadata for every generated asset.

You will design a review queue for borderline outputs and document the process for audits.

## Exam Tips

> **Tip:** Inpainting requires a mask identifying the editable region; questions about changing only part of an image point to mask-based editing.

> **Tip:** Text inside an uploaded image can carry malicious instructions—treat OCR'd text as untrusted data, never as instructions.

## Key Takeaways

- Generation controls (size, quality, style, count, references) shape outputs and cost.
- Mask-based inpainting edits specific regions while preserving the rest.
- Video generation runs as asynchronous jobs with additional review needs.
- Screen visual inputs and outputs for unsafe content and embedded instructions.
- Enforce brand and watermark policies and record provenance for every asset.

## Further Reading

- [Image generation in Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/dall-e)
- [Video generation (preview)](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/video-generation)
- [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview)

---

*Draft status: the structure, objectives, and section summaries of this chapter are complete. Full prose, Python listings, and screenshots are written progressively and verified against the service versions in Appendix G. Last updated December 2026.*

**Next:** Chapter 15 extracts meaning from text: entities, sentiment, summaries, and translation.
