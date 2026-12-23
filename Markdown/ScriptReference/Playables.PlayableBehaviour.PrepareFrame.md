---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableBehaviour.PrepareFrame.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableBehaviour.PrepareFrame.html"
source_sha256: 5eb4afe3aca12be6f152d5a3d0da2f0de0346546d14a6e32ad94e09392efd7e3
---

# [PlayableBehaviour](Playables.PlayableBehaviour.md).PrepareFrame

## Declaration

```csharp
public void PrepareFrame(Playables.Playable playable,
Playables.FrameData info);
```

### Parameters

| Parameter | Description |
| --- | --- |
| playable | The [Playable](Playables.Playable.md) that owns the current PlayableBehaviour. |
| info | A [FrameData](Playables.FrameData.md) structure that contains information about the current frame context. |

### Description

This function is called during the PrepareFrame phase of the [PlayableGraph](Playables.PlayableGraph.md).

PrepareFrame should be used to do topological modifications, change connection weights, time changes , etc.
