---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimationMixerPlayable.Create.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimationMixerPlayable.Create.html"
source_sha256: 85c3e8b79db6c12dea765ae349e6cd7db5cab6196444edea131ca0e41cf58ef0
---

# [AnimationMixerPlayable](Animations.AnimationMixerPlayable.md).Create

## Declaration

```csharp
public static Animations.AnimationMixerPlayable Create(Playables.PlayableGraph graph,
int inputCount);
```

### Parameters

| Parameter | Description |
| --- | --- |
| graph | The [PlayableGraph](Playables.PlayableGraph.md) that will contain the new [AnimationMixerPlayable](Animations.AnimationMixerPlayable.md). |
| inputCount | The number of inputs that the mixer will update. |

### Returns

**AnimationMixerPlayable**
Returns a new [AnimationMixerPlayable](Animations.AnimationMixerPlayable.md) linked to the [PlayableGraph](Playables.PlayableGraph.md).

### Description

Creates an [AnimationMixerPlayable](Animations.AnimationMixerPlayable.md) in the [PlayableGraph](Playables.PlayableGraph.md).
