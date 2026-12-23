---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimationHumanStream.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimationHumanStream.html"
source_sha256: 4ee84a534fcaaa61c7f8d17f68a26265c20ed43cbc6572ec967ca25773afa0bd
---

# AnimationHumanStream

struct in
UnityEngine.Animations

/

Implemented in:[UnityEngine.AnimationModule](UnityEngine.AnimationModule.md)

## Declaration

```csharp

```

### Description

The humanoid stream of animation data passed from one [Playable](Playables.Playable.md) to another.

The AnimationHumanStream structure is passed through the animation [Playable](Playables.Playable.md) structures, like [AnimationClipPlayable](Animations.AnimationClipPlayable.md) and [AnimationMixerPlayable](Animations.AnimationMixerPlayable.md). They can be modified when used with an [IAnimationJobPlayable](Animations.IAnimationJobPlayable.md), like the [AnimationScriptPlayable](Animations.AnimationScriptPlayable.md).  
  
The Playables implementing [IAnimationJobPlayable](Animations.IAnimationJobPlayable.md) take a custom C# job, which must implement [IAnimationJob](Animations.IAnimationJob.md), and the AnimationHumanStream is then passed to its callbacks during the animation processing pass.  
  
Additional resources: [AnimationStream](Animations.AnimationStream.md), [AnimationStream.isHumanStream](Animations.AnimationStream-isHumanStream.md), and AnimationStream.AsHuman().

### Properties

| Property | Description |
| --- | --- |
| [bodyLocalPosition](Animations.AnimationHumanStream-bodyLocalPosition.md) | The position of the body center of mass relative to the root. |
| [bodyLocalRotation](Animations.AnimationHumanStream-bodyLocalRotation.md) | The rotation of the body center of mass relative to the root. |
| [bodyPosition](Animations.AnimationHumanStream-bodyPosition.md) | The position of the body center of mass in world space. |
| [bodyRotation](Animations.AnimationHumanStream-bodyRotation.md) | The rotation of the body center of mass in world space. |
| [humanScale](Animations.AnimationHumanStream-humanScale.md) | The scale of the Avatar. (Read Only) |
| [isValid](Animations.AnimationHumanStream-isValid.md) | Returns true if the stream is valid; false otherwise. (Read Only) |
| [leftFootHeight](Animations.AnimationHumanStream-leftFootHeight.md) | The left foot height from the floor. (Read Only) |
| [leftFootVelocity](Animations.AnimationHumanStream-leftFootVelocity.md) | The left foot velocity from the last evaluated frame. (Read Only) |
| [rightFootHeight](Animations.AnimationHumanStream-rightFootHeight.md) | The right foot height from the floor. (Read Only) |
| [rightFootVelocity](Animations.AnimationHumanStream-rightFootVelocity.md) | The right foot velocity from the last evaluated frame. (Read Only) |

### Public Methods

| Method | Description |
| --- | --- |
| [GetGoalLocalPosition](Animations.AnimationHumanStream.GetGoalLocalPosition.md) | Returns the position of this IK goal relative to the root. |
| [GetGoalLocalRotation](Animations.AnimationHumanStream.GetGoalLocalRotation.md) | Returns the rotation of this IK goal relative to the root. |
| [GetGoalPosition](Animations.AnimationHumanStream.GetGoalPosition.md) | Returns the position of this IK goal in world space. |
| [GetGoalPositionFromPose](Animations.AnimationHumanStream.GetGoalPositionFromPose.md) | Returns the position of this IK goal in world space computed from the stream current pose. |
| [GetGoalRotation](Animations.AnimationHumanStream.GetGoalRotation.md) | Returns the rotation of this IK goal in world space. |
| [GetGoalRotationFromPose](Animations.AnimationHumanStream.GetGoalRotationFromPose.md) | Returns the rotation of this IK goal in world space computed from the stream current pose. |
| [GetGoalWeightPosition](Animations.AnimationHumanStream.GetGoalWeightPosition.md) | Returns the position weight of the IK goal. |
| [GetGoalWeightRotation](Animations.AnimationHumanStream.GetGoalWeightRotation.md) | Returns the rotation weight of the IK goal. |
| [GetHintPosition](Animations.AnimationHumanStream.GetHintPosition.md) | Returns the position of this IK Hint in world space. |
| [GetHintWeightPosition](Animations.AnimationHumanStream.GetHintWeightPosition.md) | Returns the position weight of the IK Hint. |
| [GetMuscle](Animations.AnimationHumanStream.GetMuscle.md) | Returns the muscle value. |
| [ResetToStancePose](Animations.AnimationHumanStream.ResetToStancePose.md) | Reset the current pose to the stance pose (T Pose). |
| [SetGoalLocalPosition](Animations.AnimationHumanStream.SetGoalLocalPosition.md) | Sets the position of this IK goal relative to the root. |
| [SetGoalLocalRotation](Animations.AnimationHumanStream.SetGoalLocalRotation.md) | Sets the rotation of this IK goal relative to the root. |
| [SetGoalPosition](Animations.AnimationHumanStream.SetGoalPosition.md) | Sets the position of this IK goal in world space. |
| [SetGoalRotation](Animations.AnimationHumanStream.SetGoalRotation.md) | Sets the rotation of this IK goal in world space. |
| [SetGoalWeightPosition](Animations.AnimationHumanStream.SetGoalWeightPosition.md) | Sets the position weight of the IK goal. |
| [SetGoalWeightRotation](Animations.AnimationHumanStream.SetGoalWeightRotation.md) | Sets the rotation weight of the IK goal. |
| [SetHintPosition](Animations.AnimationHumanStream.SetHintPosition.md) | Sets the position of this IK hint in world space. |
| [SetHintWeightPosition](Animations.AnimationHumanStream.SetHintWeightPosition.md) | Sets the position weight of the IK Hint. |
| [SetLookAtBodyWeight](Animations.AnimationHumanStream.SetLookAtBodyWeight.md) | Sets the LookAt body weight. |
| [SetLookAtClampWeight](Animations.AnimationHumanStream.SetLookAtClampWeight.md) | Sets the LookAt clamp weight. |
| [SetLookAtEyesWeight](Animations.AnimationHumanStream.SetLookAtEyesWeight.md) | Sets the LookAt eyes weight. |
| [SetLookAtHeadWeight](Animations.AnimationHumanStream.SetLookAtHeadWeight.md) | Sets the LookAt head weight. |
| [SetLookAtPosition](Animations.AnimationHumanStream.SetLookAtPosition.md) | Sets the look at position in world space. |
| [SetMuscle](Animations.AnimationHumanStream.SetMuscle.md) | Sets the muscle value. |
| [SolveIK](Animations.AnimationHumanStream.SolveIK.md) | Execute the IK solver. |
