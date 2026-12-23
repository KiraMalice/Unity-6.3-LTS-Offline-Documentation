---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableBehaviour.PrepareData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableBehaviour.PrepareData.html"
source_sha256: c41d6058f63da28b7df12166140a1a3a8d54fd3729ca69d4de104cac5c78e026
---

# [PlayableBehaviour](Playables.PlayableBehaviour.md).PrepareData

## Declaration

```csharp
public void PrepareData(Playables.Playable playable,
Playables.FrameData info);
```

### Parameters

| Parameter | Description |
| --- | --- |
| playable | The [Playable](Playables.Playable.md) that owns the current PlayableBehaviour. |
| info | A [FrameData](Playables.FrameData.md) structure that contains information about the current frame context. |

### Description

This function is called during the PrepareData phase of the [PlayableGraph](Playables.PlayableGraph.md).

PrepareData is called as long as the playable is delayed.
