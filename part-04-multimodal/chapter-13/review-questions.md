# Chapter 13 Review Questions: Understand Images and Video

> **Last updated:** December 2026 · Questions are original, written by the author, and are not taken from any exam.

Answer each question before you check the answer key at the end of this file. Treat any question you miss, or guess correctly, as a signal to revisit the referenced section.

### Question 13.1

A claims portal needs short alt text for screen readers and a longer description for reviewers. What should you generate?

- **A.** A concise alt text plus a separate extended description
- **B.** One long alt text
- **C.** Only a caption
- **D.** No description

### Question 13.2

You need repeatable extraction of the same fields from thousands of inspection photos. Which approach is most suitable?

- **A.** Free-form chat prompts with high temperature
- **B.** Text translation
- **C.** Speech synthesis
- **D.** A Content Understanding analyzer with defined fields

### Question 13.3

A model answers 'the seal is broken' for an image where the seal is not visible. What design control helps?

- **A.** Increase image resolution only
- **B.** Use a batch deployment
- **C.** Require evidence and allow an 'insufficient evidence' answer
- **D.** Disable logging

### Question 13.4

Which task is best suited to video analysis with segment-level output?

- **A.** Translating an email
- **B.** Identifying when unsafe stacking occurs in a loading video
- **C.** Classifying sentiment in a review
- **D.** Generating an image from text

### Question 13.5

What affects both the cost and accuracy of sending images to a multimodal model?

- **A.** Image resolution and detail settings
- **B.** The deployment name
- **C.** Resource tags
- **D.** The index schema

---

## Answer Key and Explanations

**13.1 — Correct answer: A.** Accessibility guidance keeps alt text concise and provides extended descriptions separately when detail is needed.

**13.2 — Correct answer: D.** Analyzers with defined schemas provide structured, consistent outputs at scale.

**13.3 — Correct answer: C.** Requiring evidence and permitting abstention reduces fabricated visual claims.

**13.4 — Correct answer: B.** Video analysis segments footage and describes events with timestamps.

**13.5 — Correct answer: A.** Higher detail increases tokens consumed and can improve fine-grained recognition.
