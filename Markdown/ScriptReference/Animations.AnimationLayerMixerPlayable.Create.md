---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimationLayerMixerPlayable.Create.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimationLayerMixerPlayable.Create.html"
source_sha256: d5c3d12e48f0402ef4fc6ce6c2efba55eb76fb8565d7a130f374b87b2c142666
---

# [AnimationLayerMixerPlayable](Animations.AnimationLayerMixerPlayable.md).Create

## Declaration

```csharp
public static Animations.AnimationLayerMixerPlayable Create(Playables.PlayableGraph graph,
int inputCount,
bool singleLayerOptimization);
```

### Parameters

| Parameter | Description |
| --- | --- |
| graph | The [PlayableGraph](Playables.PlayableGraph.md) that will contain the new [AnimationLayerMixerPlayable](Animations.AnimationLayerMixerPlayable.md). |
| inputCount | The number of layers. |
| singleLayerOptimization | This optimization automatically sets the weight of the first animation layer to 1. Set to true If your layer mixer has a single animation layer and you want to bypass unnecessary weight calculations. This optimization is automatically set to false if your layer mixer has multiple animation layers. |

### Returns

**AnimationLayerMixerPlayable**
A new [AnimationLayerMixerPlayable](Animations.AnimationLayerMixerPlayable.md) linked to the [PlayableGraph](Playables.PlayableGraph.md).

### Description

Creates an [AnimationLayerMixerPlayable](Animations.AnimationLayerMixerPlayable.md) in the [PlayableGraph](Playables.PlayableGraph.md).
