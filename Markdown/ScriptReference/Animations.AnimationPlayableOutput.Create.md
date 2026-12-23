---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimationPlayableOutput.Create.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimationPlayableOutput.Create.html"
source_sha256: ab6d54bdc1f6890ab0df73e6445a16b18280ad4e18b27e1c94be67fedb59e3b7
---

# [AnimationPlayableOutput](Animations.AnimationPlayableOutput.md).Create

## Declaration

```csharp
public static Animations.AnimationPlayableOutput Create(Playables.PlayableGraph graph,
string name,
Animator target);
```

### Parameters

| Parameter | Description |
| --- | --- |
| graph | The [PlayableGraph](Playables.PlayableGraph.md) that will contain the [AnimationPlayableOutput](Animations.AnimationPlayableOutput.md). |
| name | The name of the output. |
| target | The [Animator](Animator.md) that will process the [PlayableGraph](Playables.PlayableGraph.md). |

### Returns

**AnimationPlayableOutput**
A new [AnimationPlayableOutput](Animations.AnimationPlayableOutput.md) attached to the [PlayableGraph](Playables.PlayableGraph.md).

### Description

Creates an [AnimationPlayableOutput](Animations.AnimationPlayableOutput.md) in the [PlayableGraph](Playables.PlayableGraph.md).

The [Animator](Animator.md) plays the source [Playable](Playables.Playable.md) of the [AnimationPlayableOutput](Animations.AnimationPlayableOutput.md). This source Playable can be set with SetSourcePlayable.
