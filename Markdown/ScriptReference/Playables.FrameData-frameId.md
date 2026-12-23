---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.FrameData-frameId.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.FrameData-frameId.html"
source_sha256: 2273366c0dbe398f03371ad78dbb9fab2a11e90a2ef97d74f6cedb6f94b5f3f7
---

# [FrameData](Playables.FrameData.md).frameId

## Declaration

```csharp
public ulong frameId;
```

### Description

The current frame identifier.

The frameId is incremented by 1 for every call to Playable.PrepareFrame and incremented by 2 for every call to [PlayableGraph.Evaluate](Playables.PlayableGraph.Evaluate.md).
