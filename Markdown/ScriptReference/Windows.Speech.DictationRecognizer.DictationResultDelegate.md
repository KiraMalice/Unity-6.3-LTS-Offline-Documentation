---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windows.Speech.DictationRecognizer.DictationResultDelegate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windows.Speech.DictationRecognizer.DictationResultDelegate.html"
source_sha256: c32ba0d966fc800c365c87a1bea2453ea2affb8af5c8db98b67872e567aa44ea
---

# [DictationRecognizer](Windows.Speech.DictationRecognizer.md).DictationResultDelegate

## Declaration

```csharp
public delegate void DictationResultDelegate(string text,
Windows.Speech.ConfidenceLevel confidence);
```

### Parameters

| Parameter | Description |
| --- | --- |
| text | The recognized text. |
| confidence | The confidence level at which the text was recognized. |

### Description

Callback indicating a phrase has been recognized with the specified confidence level. You should register with DictationResult event.
