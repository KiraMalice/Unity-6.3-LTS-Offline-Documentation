---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorControllerPlayable.Create.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorControllerPlayable.Create.html"
source_sha256: 7036732e3cba582c1bb7bb60ead90ad1e7291dd98c62529c188ee65a77a2239d
---

# [AnimatorControllerPlayable](Animations.AnimatorControllerPlayable.md).Create

## Declaration

```csharp
public static Animations.AnimatorControllerPlayable Create(Playables.PlayableGraph graph,
RuntimeAnimatorController controller);
```

### Parameters

| Parameter | Description |
| --- | --- |
| graph | The [PlayableGraph](Playables.PlayableGraph.md) object that will own the AnimatorControllerPlayable. |
| controller | The [RuntimeAnimatorController](RuntimeAnimatorController.md) that will be added in the graph. |

### Returns

**AnimatorControllerPlayable**
A [AnimatorControllerPlayable](Animations.AnimatorControllerPlayable.md).

### Description

Creates an [AnimatorControllerPlayable](Animations.AnimatorControllerPlayable.md) in the [PlayableGraph](Playables.PlayableGraph.md).
