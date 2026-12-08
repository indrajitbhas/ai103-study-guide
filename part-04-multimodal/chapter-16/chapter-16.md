---
chapter: 16
title: "Add Speech and Audio Interactions"
part: "Part IV — Work with Images, Video, Text, and Speech"
exam_domains: ['Implement text analysis solutions (10–15%)']
last_updated: "December 2026"
skills_baseline: "April 16, 2026"
---

# Chapter 16: Add Speech and Audio Interactions

> **Exam domain(s):** Implement text analysis solutions (10–15%)  
> **Skills baseline:** Microsoft AI-103 skills measured as of April 16, 2026  
> **Last updated:** December 2026

Voice is the most natural interface for many users, from drivers on the road to customers calling a support line. This chapter adds speech to the Tidewater assistant: speech-to-text, text-to-speech, real-time voice interactions with agents, custom speech models for domain vocabulary, multimodal reasoning over audio, and speech translation.

## Learning Objectives

By the end of this chapter, you will be able to:

1. Implement speech-to-text and text-to-speech for agent interactions.
2. Integrate speech as an agent modality using real-time audio capabilities.
3. Improve recognition of domain terms with custom speech models and phrase lists.
4. Reason over audio inputs with multimodal models.
5. Translate speech into other languages with Speech translation and language models.

## Exam Objectives in Focus

This chapter supports the following areas of the published skills outline (paraphrased; always confirm against the current official study guide):

- Converting speech to text and text to speech for agentic interactions
- Integrating speech as an agent modality, including custom speech models
- Enabling multimodal reasoning from audio inputs
- Translating speech with language models and Foundry Tools

## What You Will Build

Tidewater drivers need hands-free access to delivery instructions, and the call centre wants to transcribe and summarise calls in three languages. You will build a voice front end for the Shipment Agent, a custom speech model that recognises depot names and tracking-number formats, a call-summary pipeline, and live speech translation for cross-border calls.

![Figure 16.1: A voice front end for the Shipment Agent](images/fig-16-1-voice-agent.svg)

*Figure 16.1: A voice front end for the Shipment Agent*

## 16.1 Speech-to-Text Fundamentals

This section covers real-time and batch transcription, diarisation, word-level timestamps, profanity handling, and language identification. You will choose between the Speech service and audio-capable models based on accuracy, latency, and features.

You will process recorded calls in batch and stream microphone audio in real time.

## 16.2 Text-to-Speech and Voice Design

Here you synthesise speech with neural voices, control pronunciation and prosody with SSML, and design voice responses that are short and clear for listeners.

The section covers responsible use of synthetic voices, including disclosure and consent.

![Figure 16.2: Batch call transcription, translation, and summarisation](images/fig-16-2-call-analytics.svg)

*Figure 16.2: Batch call transcription, translation, and summarisation*

## 16.3 Real-Time Voice Agents

This section connects real-time audio to an agent so users can speak and hear responses with low latency. You will handle interruptions, turn detection, and tool calls during voice conversations.

You will compare a pipeline approach (STT → agent → TTS) with native real-time audio models.

## 16.4 Custom Speech and Domain Vocabulary

Generic models stumble on depot names and alphanumeric codes. This section improves accuracy with phrase lists and custom speech models trained on domain text and audio, and measures word error rate before and after.

You will decide when a phrase list is sufficient and when a custom model is justified.

## 16.5 Audio Reasoning and Speech Translation

The final section sends audio to multimodal models for summarisation and question answering, and implements speech translation for live conversations and recordings.

You will combine transcripts with the text-analysis techniques of Chapter 15 to produce multilingual call summaries.

## Exam Tips

> **Tip:** Word error rate (WER) is the standard metric for speech recognition accuracy; custom speech is the answer when domain terms are consistently misrecognised.

> **Tip:** SSML controls pronunciation, pauses, and speaking style in text-to-speech.

## Key Takeaways

- Choose real-time or batch transcription based on latency and volume.
- SSML and neural voices produce clear, controllable speech output.
- Real-time voice agents need turn detection and interruption handling.
- Phrase lists and custom speech models fix domain vocabulary errors; measure with WER.
- Speech translation and audio reasoning extend the assistant across languages and modalities.

## Further Reading

- [Azure AI Speech documentation](https://learn.microsoft.com/azure/ai-services/speech-service/)
- [Custom speech overview](https://learn.microsoft.com/azure/ai-services/speech-service/custom-speech-overview)
- [Realtime audio with Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/realtime-audio)

---

*Draft status: the structure, objectives, and section summaries of this chapter are complete. Full prose, Python listings, and screenshots are written progressively and verified against the service versions in Appendix G. Last updated December 2026.*

**Next:** Part V turns documents into structured information and governs the complete system responsibly.
