---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windows.Speech.DictationRecognizer.DictationHypothesisDelegate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windows.Speech.DictationRecognizer.DictationHypothesisDelegate.html"
source_sha256: 661e9554509efcd02ac7467e3462b748eedbf391ee662bbc4905c374b15d23d6
---

# [DictationRecognizer](Windows.Speech.DictationRecognizer.md).DictationHypothesisDelegate

## Declaration

```csharp
public delegate void DictationHypothesisDelegate(string text);
```

### Parameters

| Parameter | Description |
| --- | --- |
| text | The text that the recognizer believes may have been recognized. |

### Description

Callback indicating a hypothesis change event. You should register with DictationHypothesis event.
