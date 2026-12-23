---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoPlayer-sendFrameReadyEvents.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoPlayer-sendFrameReadyEvents.html"
source_sha256: 777ab6c5e9421f22ac77481bfd6421ae94eed1a3563398c32305a1a2e45a19c4
---

# [VideoPlayer](Video.VideoPlayer.md).sendFrameReadyEvents

## Declaration

```csharp
public bool sendFrameReadyEvents;
```

### Description

Enables the frameReady events.

If set to `true`, any delegates registered with [VideoPlayer.frameReady](Video.VideoPlayer-frameReady.md) will be invoked when a frame is ready to be drawn. If set to `false`, the registered delegates will not be invoked.
