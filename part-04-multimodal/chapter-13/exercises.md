# Chapter 13 Exercises: Understand Images and Video

> **Last updated:** December 2026 · Labs use Python 3.11+ and the package versions listed in Appendix G.

These hands-on exercises reinforce the chapter. Run them in a dedicated resource group so that cleanup is a single operation, and review the cost notes in Appendix C before you start. Every lab is written for keyless (Microsoft Entra ID) authentication through `DefaultAzureCredential` unless a step states otherwise.

## Exercise 13.1: Caption, Describe, and Question Images

**Objective:** Build a damage-assessment function using a multimodal model.

**Estimated time:** 50 minutes

**Prerequisites:**

- A multimodal chat deployment
- Sample photos in `labs/ch13/images/`

### Steps

1. Send one image with an instruction to produce a caption of at most 15 words.
2. Request alt text (maximum 125 characters) and a separate extended description.
3. Ask three yes/no questions about the damage and require evidence in each answer.
4. Return a structured result with damage category, severity (1–5), and confidence.
5. Test with a blurry image and confirm the model reports insufficient evidence.

### Expected Results

- Concise captions, compliant alt text, and evidence-based answers.
- Low-quality images handled without fabricated detail.

### Cleanup

- None.

## Exercise 13.2: Analyse a Video with Content Understanding

**Objective:** Segment a loading video and flag frames that violate a stacking rule.

**Estimated time:** 50 minutes

**Prerequisites:**

- A Content Understanding-enabled Foundry resource
- Sample video in `labs/ch13/video/`

### Steps

1. Create a video analyzer with a custom field `unsafe_stacking` (boolean) and `description`.
2. Submit the video and poll for results.
3. List segments with timestamps, descriptions, and the custom field value.
4. Compare results between a single-task configuration and a pro-mode configuration.

### Expected Results

- A timestamped segment report highlighting unsafe stacking.

### Cleanup

- Delete the analyzer and uploaded video if no longer needed.
