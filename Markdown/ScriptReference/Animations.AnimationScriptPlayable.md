---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimationScriptPlayable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimationScriptPlayable.html"
source_sha256: c5abdd45440aedf945a753a0f64f157694c65b609725a6bc0460336ae845b934
---

# AnimationScriptPlayable

struct in
UnityEngine.Animations

/

Implemented in:[UnityEngine.AnimationModule](UnityEngine.AnimationModule.md)

  

Implements interfaces:[IAnimationJobPlayable](Animations.IAnimationJobPlayable.md), [IPlayable](Playables.IPlayable.md)

## Declaration

```csharp

```

### Description

A [Playable](Playables.Playable.md) that can run a custom, multi-threaded animation job.

This playable allows to create a custom C# job that will give read and write access to the [AnimationStream](Animations.AnimationStream.md) during the animation process pass in the [PlayableGraph](Playables.PlayableGraph.md). The C# job must implement the interface [IAnimationJob](Animations.IAnimationJob.md).  
  
NOTE: You can use [PlayableExtensions](Playables.PlayableExtensions.md) methods with AnimationScriptPlayable objects.  
  
Additional resources: [IAnimationJob](Animations.IAnimationJob.md), and [AnimationScriptPlayable.Create](Animations.AnimationScriptPlayable.Create.md).

### Public Methods

| Method | Description |
| --- | --- |
| [GetJobData](Animations.AnimationScriptPlayable.GetJobData.md) | Gets the job data contained in the playable. |
| [GetProcessInputs](Animations.AnimationScriptPlayable.GetProcessInputs.md) | Returns whether the playable inputs will be processed or not. |
| [SetJobData](Animations.AnimationScriptPlayable.SetJobData.md) | Sets a new job data in the playable. |
| [SetProcessInputs](Animations.AnimationScriptPlayable.SetProcessInputs.md) | Sets the new value for processing the inputs or not. |

### Static Methods

| Method | Description |
| --- | --- |
| [Create](Animations.AnimationScriptPlayable.Create.md) | Creates an AnimationScriptPlayable in the PlayableGraph. |
