---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.ScriptPlayable_1.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.ScriptPlayable_1.html"
source_sha256: a2a0a5d00a8188141dec5799897feffe957fc04a75bed0dfacae6e8aab11f800
---

# ScriptPlayable<T0>

struct in
UnityEngine.Playables

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

  

Implements interfaces:[IPlayable](Playables.IPlayable.md)

## Declaration

```csharp

```

### Description

A [IPlayable](Playables.IPlayable.md) implementation that contains a [PlayableBehaviour](Playables.PlayableBehaviour.md) for the [PlayableGraph](Playables.PlayableGraph.md). [PlayableBehaviour](Playables.PlayableBehaviour.md) can be used to write custom Playable that implement their own PrepareFrame callback.

A branch of a [PlayableGraph](Playables.PlayableGraph.md) must be connected to an output to be evaluated.

NOTE: You can use [PlayableExtensions](Playables.PlayableExtensions.md) methods with ScriptPlayable objects.
