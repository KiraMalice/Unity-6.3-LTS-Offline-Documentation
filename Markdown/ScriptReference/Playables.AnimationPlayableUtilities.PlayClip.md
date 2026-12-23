---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.AnimationPlayableUtilities.PlayClip.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.AnimationPlayableUtilities.PlayClip.html"
source_sha256: f47378db46b6aae1141e1c6867b8d9d509eca434543674d6be7acb99001d2735
---

# [AnimationPlayableUtilities](Playables.AnimationPlayableUtilities.md).PlayClip

## Declaration

```csharp
public static Animations.AnimationClipPlayable PlayClip(Animator animator,
AnimationClip clip,
out Playables.PlayableGraph graph);
```

### Parameters

| Parameter | Description |
| --- | --- |
| animator | Target Animator. |
| clip | The AnimationClip to create an [AnimationClipPlayable](Animations.AnimationClipPlayable.md) for. |
| graph | The created [PlayableGraph](Playables.PlayableGraph.md). |

### Returns

**AnimationClipPlayable**
A handle to the newly-created [AnimationClipPlayable](Animations.AnimationClipPlayable.md).

### Description

Creates a [PlayableGraph](Playables.PlayableGraph.md) to be played on the given Animator. An [AnimationClipPlayable](Animations.AnimationClipPlayable.md) is also created for the given AnimationClip.
