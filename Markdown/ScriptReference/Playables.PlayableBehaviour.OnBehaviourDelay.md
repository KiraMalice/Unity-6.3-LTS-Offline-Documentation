---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableBehaviour.OnBehaviourDelay.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableBehaviour.OnBehaviourDelay.html"
source_sha256: 33dfe66a6e7d79064a6592bad4d6189e57af5d31587aa3d6994c1ce002d915fb
---

**Method group is Obsolete**

# [PlayableBehaviour](Playables.PlayableBehaviour.md).OnBehaviourDelay

## Declaration

```csharp
Obsolete 


public void OnBehaviourDelay(Playables.Playable playable,
Playables.FrameData info);
```

### Parameters

| Parameter | Description |
| --- | --- |
| playable | The [Playable](Playables.Playable.md) that owns the current PlayableBehaviour. |
| info | A [FrameData](Playables.FrameData.md) structure that contains information about the current frame context. |

### Description

This function is called when the [Playable](Playables.Playable.md) play state is changed to Playables.PlayState.Delayed.
