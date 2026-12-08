# Chapter 16 Exercises: Add Speech and Audio Interactions

> **Last updated:** December 2026 · Labs use Python 3.11+ and the package versions listed in Appendix G.

These hands-on exercises reinforce the chapter. Run them in a dedicated resource group so that cleanup is a single operation, and review the cost notes in Appendix C before you start. Every lab is written for keyless (Microsoft Entra ID) authentication through `DefaultAzureCredential` unless a step states otherwise.

## Exercise 16.1: Build a Voice Front End

**Objective:** Let users speak to the Shipment Agent and hear responses.

**Estimated time:** 55 minutes

**Prerequisites:**

- A Speech-enabled Foundry resource
- Microphone access or sample WAV files
- `azure-cognitiveservices-speech` installed

### Steps

1. Transcribe a sample utterance asking for a shipment status.
2. Send the transcript to the Shipment Agent and capture the reply.
3. Synthesise the reply with a neural voice and SSML that slows down tracking numbers.
4. Add a phrase list containing depot names and re-test a difficult utterance.

### Expected Results

- End-to-end spoken interaction with correct tracking number pronunciation.

### Cleanup

- None.

## Exercise 16.2: Transcribe, Translate, and Summarise Calls

**Objective:** Process recorded calls into multilingual summaries.

**Estimated time:** 50 minutes

**Prerequisites:**

- Sample calls in `labs/ch16/calls/`

### Steps

1. Run batch transcription with diarisation on the sample calls.
2. Translate Spanish and Portuguese transcripts to English.
3. Redact PII and summarise each call with sentiment and action items.
4. Calculate word error rate against the provided reference transcripts.

### Expected Results

- A summary per call and a WER figure per language.

### Cleanup

- Delete transcription jobs and output files.

**Stretch goal:** Train a custom speech model with the provided domain text and compare WER.
