---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimationPlayableOutput.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimationPlayableOutput.html"
source_sha256: eb284cb0030e652fc0cf3b2ab7e1b803df768554e451ce30b931ef3b8b25dc08
---

# AnimationPlayableOutput

struct in
UnityEngine.Animations

/

Implemented in:[UnityEngine.AnimationModule](UnityEngine.AnimationModule.md)

  

Implements interfaces:[IPlayableOutput](Playables.IPlayableOutput.md)

## Declaration

```csharp

```

### Description

A [IPlayableOutput](Playables.IPlayableOutput.md) implementation that connects the [PlayableGraph](Playables.PlayableGraph.md) to an [Animator](Animator.md) in the Scene.

**NOTE:** You can use [PlayableOutputExtensions](Playables.PlayableOutputExtensions.md) methods on AnimationPlayableOutput objects.

### Public Methods

| Method | Description |
| --- | --- |
| [GetTarget](Animations.AnimationPlayableOutput.GetTarget.md) | Returns the Animator that plays the animation graph. |
| [SetTarget](Animations.AnimationPlayableOutput.SetTarget.md) | Sets the Animator that plays the animation graph. |

### Static Methods

| Method | Description |
| --- | --- |
| [Create](Animations.AnimationPlayableOutput.Create.md) | Creates an AnimationPlayableOutput in the PlayableGraph. |
