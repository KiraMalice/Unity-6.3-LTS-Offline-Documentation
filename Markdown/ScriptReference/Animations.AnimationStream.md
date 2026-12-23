---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimationStream.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimationStream.html"
source_sha256: 854c7371f409760d0b8e2b1ed4f24d37cb1cdcf5adc58d83341f872cf945e3e1
---

# AnimationStream

struct in
UnityEngine.Animations

/

Implemented in:[UnityEngine.AnimationModule](UnityEngine.AnimationModule.md)

## Declaration

```csharp

```

### Description

The stream of animation data passed from one [Playable](Playables.Playable.md) to another.

The AnimationStream structure is passed through the animation [Playable](Playables.Playable.md) structures, like [AnimationClipPlayable](Animations.AnimationClipPlayable.md) and [AnimationMixerPlayable](Animations.AnimationMixerPlayable.md). They can be modified when used with an [IAnimationJobPlayable](Animations.IAnimationJobPlayable.md), like the [AnimationScriptPlayable](Animations.AnimationScriptPlayable.md).  
  
The Playables implementing [IAnimationJobPlayable](Animations.IAnimationJobPlayable.md) take a custom C# job, which must implement [IAnimationJob](Animations.IAnimationJob.md), and the AnimationStream is then passed to its callbacks during the animation processing pass.  
  
Additional resources: [IAnimationJob](Animations.IAnimationJob.md), [AnimationScriptPlayable](Animations.AnimationScriptPlayable.md), [TransformStreamHandle](Animations.TransformStreamHandle.md), [PropertyStreamHandle](Animations.PropertyStreamHandle.md), [TransformSceneHandle](Animations.TransformSceneHandle.md), and [PropertySceneHandle](Animations.PropertySceneHandle.md).

### Properties

| Property | Description |
| --- | --- |
| [angularVelocity](Animations.AnimationStream-angularVelocity.md) | Gets or sets the avatar angular velocity for the evaluated frame. |
| [deltaTime](Animations.AnimationStream-deltaTime.md) | Gets the delta time for the evaluated frame. (Read Only) |
| [inputStreamCount](Animations.AnimationStream-inputStreamCount.md) | Gets the number of input streams. (Read Only) |
| [isHumanStream](Animations.AnimationStream-isHumanStream.md) | Returns true if the stream is from a humanoid avatar; false otherwise. (Read Only) |
| [isValid](Animations.AnimationStream-isValid.md) | Returns true if the stream is valid; false otherwise. (Read Only) |
| [rootMotionPosition](Animations.AnimationStream-rootMotionPosition.md) | Gets the root motion position for the evaluated frame. (Read Only) |
| [rootMotionRotation](Animations.AnimationStream-rootMotionRotation.md) | Gets the root motion rotation for the evaluated frame. (Read Only) |
| [velocity](Animations.AnimationStream-velocity.md) | Gets or sets the avatar velocity for the evaluated frame. |

### Public Methods

| Method | Description |
| --- | --- |
| [AsHuman](Animations.AnimationStream.AsHuman.md) | Gets the same stream, but as an AnimationHumanStream. |
| [CopyAnimationStreamMotion](Animations.AnimationStream.CopyAnimationStreamMotion.md) | Deep copies motion from a source animation stream to the current animation stream. |
| [GetInputStream](Animations.AnimationStream.GetInputStream.md) | Gets the AnimationStream of the playable input at index. |
| [GetInputWeight](Animations.AnimationStream.GetInputWeight.md) | Gets the weight of the Playable connected at a specific input index. |
