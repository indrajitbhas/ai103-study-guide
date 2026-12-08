# Chapter 16 Review Questions: Add Speech and Audio Interactions

> **Last updated:** December 2026 · Questions are original, written by the author, and are not taken from any exam.

Answer each question before you check the answer key at the end of this file. Treat any question you miss, or guess correctly, as a signal to revisit the referenced section.

### Question 16.1

Depot names are consistently misrecognised in transcripts. What should you try first?

- **A.** Increase TTS speaking rate
- **B.** Use image analysis
- **C.** Switch to batch deployment
- **D.** Add a phrase list, then consider a custom speech model

### Question 16.2

Which metric evaluates speech recognition accuracy?

- **A.** BLEU
- **B.** Groundedness
- **C.** Word error rate
- **D.** Tokens per minute

### Question 16.3

You must control pauses and pronunciation of tracking numbers in synthesised speech. What should you use?

- **A.** JSON mode
- **B.** SSML
- **C.** Semantic ranking
- **D.** Content Understanding

### Question 16.4

Call recordings must indicate which speaker said what. Which feature is required?

- **A.** Diarisation
- **B.** Translation
- **C.** Inpainting
- **D.** Vectorisation

### Question 16.5

A driver interrupts the assistant mid-sentence. What capability must a real-time voice agent support?

- **A.** Batch transcription
- **B.** Document translation
- **C.** Index projections
- **D.** Turn detection and interruption handling

---

## Answer Key and Explanations

**16.1 — Correct answer: D.** Phrase lists quickly bias recognition toward known terms; custom models address persistent errors.

**16.2 — Correct answer: C.** WER measures substitutions, deletions, and insertions relative to a reference transcript.

**16.3 — Correct answer: B.** SSML provides fine-grained control over pronunciation, pauses, and prosody.

**16.4 — Correct answer: A.** Diarisation separates and labels speakers in transcription.

**16.5 — Correct answer: D.** Real-time voice agents must detect user speech and stop or adapt output promptly.
