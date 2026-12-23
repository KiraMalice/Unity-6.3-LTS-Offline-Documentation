---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimationClipPlayable.Create.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimationClipPlayable.Create.html"
source_sha256: d878a0745e82506a995af847bd3cac5836d128c441ec13f1b7801c779d1173c2
---

# [AnimationClipPlayable](Animations.AnimationClipPlayable.md).Create

## Declaration

```csharp
public static Animations.AnimationClipPlayable Create(Playables.PlayableGraph graph,
AnimationClip clip);
```

### Parameters

| Parameter | Description |
| --- | --- |
| graph | The PlayableGraph object that will own the AnimationClipPlayable. |
| clip | The AnimationClip that will be added in the PlayableGraph. |

### Returns

**AnimationClipPlayable**
A [AnimationClipPlayable](Animations.AnimationClipPlayable.md) linked to the [PlayableGraph](Playables.PlayableGraph.md).

### Description

Creates an [AnimationClipPlayable](Animations.AnimationClipPlayable.md) in the [PlayableGraph](Playables.PlayableGraph.md).
