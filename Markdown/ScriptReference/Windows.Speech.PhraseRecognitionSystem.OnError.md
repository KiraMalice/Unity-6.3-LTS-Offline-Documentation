---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windows.Speech.PhraseRecognitionSystem.OnError.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windows.Speech.PhraseRecognitionSystem.OnError.html"
source_sha256: 0b0edbbfedee071f613ce23ef32f0a1f05083999638f7a86220ed0d9a713b078
---

# [PhraseRecognitionSystem](Windows.Speech.PhraseRecognitionSystem.md).OnError

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| value | Delegate that will be invoked when the event occurs. |

### Description

Event that gets invoked when phrase recognition system encounters an error.

If any errors occurred due to issues the user can fix (e.g. the microphone being unavailable), you should tell the user to correct the issue. In this example, you should show a message asking the user to reconnect the microphone and then attempt to restart the phrase recognition system.
