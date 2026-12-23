---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoPlayer.FrameReadyEventHandler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoPlayer.FrameReadyEventHandler.html"
source_sha256: 858130484ecbc8d7eeddc64885b59f27318342595813d36efad308fd199e3a9d
---

# [VideoPlayer](Video.VideoPlayer.md).FrameReadyEventHandler

## Declaration

```csharp
public delegate void FrameReadyEventHandler(Video.VideoPlayer source,
long frameIdx);
```

### Parameters

| Parameter | Description |
| --- | --- |
| source | The [VideoPlayer](Video.VideoPlayer.md) that is emitting the event. |
| frameNum | The current frame of the [VideoPlayer](Video.VideoPlayer.md). |

### Description

Delegate type for [VideoPlayer](Video.VideoPlayer.md) events that carry a frame number.
