---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windows.Speech.DictationCompletionCause.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windows.Speech.DictationCompletionCause.html"
source_sha256: 6efc8795522e764df0ad899efec9ed4020816c3487e9f31ccf81b8702094ed86
---

# DictationCompletionCause

enumeration

## Declaration

```csharp

```

### Description

Represents the reason why dictation session has completed.

### Properties

| Property | Description |
| --- | --- |
| [Complete](Windows.Speech.DictationCompletionCause.Complete.md) | Dictation session has completed successfully. |
| [AudioQualityFailure](Windows.Speech.DictationCompletionCause.AudioQualityFailure.md) | Dictation session completion was caused by bad audio quality. |
| [Canceled](Windows.Speech.DictationCompletionCause.Canceled.md) | Dictation session was either cancelled, or the application was paused while dictation session was in progress. |
| [TimeoutExceeded](Windows.Speech.DictationCompletionCause.TimeoutExceeded.md) | Dictation session has reached its timeout. |
| [NetworkFailure](Windows.Speech.DictationCompletionCause.NetworkFailure.md) | Dictation session has finished because network connection was not available. |
| [MicrophoneUnavailable](Windows.Speech.DictationCompletionCause.MicrophoneUnavailable.md) | Dictation session has finished because a microphone was not available. |
| [UnknownError](Windows.Speech.DictationCompletionCause.UnknownError.md) | Dictation session has completed due to an unknown error. |
