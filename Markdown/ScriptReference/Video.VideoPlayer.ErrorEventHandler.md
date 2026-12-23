---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoPlayer.ErrorEventHandler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoPlayer.ErrorEventHandler.html"
source_sha256: 65e8f1f43b9c6d6ab48b6db5bd89c628fd44de77dac0278538b01917a7c0ce5e
---

# [VideoPlayer](Video.VideoPlayer.md).ErrorEventHandler

## Declaration

```csharp
public delegate void ErrorEventHandler(Video.VideoPlayer source,
string message);
```

### Parameters

| Parameter | Description |
| --- | --- |
| source | The [VideoPlayer](Video.VideoPlayer.md) that is emitting the event. |
| message | Message describing the error just encountered. |

### Description

Delegate type for [VideoPlayer](Video.VideoPlayer.md) events that contain an error message.
