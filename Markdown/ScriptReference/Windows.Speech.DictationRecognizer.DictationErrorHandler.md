---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windows.Speech.DictationRecognizer.DictationErrorHandler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windows.Speech.DictationRecognizer.DictationErrorHandler.html"
source_sha256: 6ec7a07cbd63b776dc45243a8f8b204108f1af43d536691dafe73c537b3b7125
---

# [DictationRecognizer](Windows.Speech.DictationRecognizer.md).DictationErrorHandler

## Declaration

```csharp
public delegate void DictationErrorHandler(string error,
int hresult);
```

### Parameters

| Parameter | Description |
| --- | --- |
| error | The error mesage. |
| hresult | HRESULT code that corresponds to the error. |

### Description

Delegate for DictationError event.
