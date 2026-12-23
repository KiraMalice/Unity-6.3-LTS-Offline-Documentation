---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.AnimationPlayableUtilities.PlayAnimatorController.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.AnimationPlayableUtilities.PlayAnimatorController.html"
source_sha256: c9b9c64e0ad27a39104bd5019fb1bee1dcbe644287ecf1c7373f48a61a3e9c0f
---

# [AnimationPlayableUtilities](Playables.AnimationPlayableUtilities.md).PlayAnimatorController

## Declaration

```csharp
public static Animations.AnimatorControllerPlayable PlayAnimatorController(Animator animator,
RuntimeAnimatorController controller,
out Playables.PlayableGraph graph);
```

### Parameters

| Parameter | Description |
| --- | --- |
| animator | Target Animator. |
| controller | The RuntimeAnimatorController to create an [AnimatorControllerPlayable](Animations.AnimatorControllerPlayable.md) for. |
| graph | The created [PlayableGraph](Playables.PlayableGraph.md). |

### Returns

**AnimatorControllerPlayable**
A handle to the newly-created [AnimatorControllerPlayable](Animations.AnimatorControllerPlayable.md).

### Description

Creates a [PlayableGraph](Playables.PlayableGraph.md) to be played on the given Animator. An [AnimatorControllerPlayable](Animations.AnimatorControllerPlayable.md) is also created for the given RuntimeAnimatorController.
