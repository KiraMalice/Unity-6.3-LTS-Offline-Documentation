---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorControllerPlayable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorControllerPlayable.html"
source_sha256: 0da485f5d4200251e7ac5065564b2c4410af8b3f67c54811d8ad0db68ef584c7
---

# AnimatorControllerPlayable

struct in
UnityEngine.Animations

/

Implemented in:[UnityEngine.AnimationModule](UnityEngine.AnimationModule.md)

  

Implements interfaces:[IPlayable](Playables.IPlayable.md)

## Declaration

```csharp

```

### Description

An implementation of [IPlayable](Playables.IPlayable.md) that controls an animation [RuntimeAnimatorController](RuntimeAnimatorController.md).

NOTE: You can use [PlayableExtensions](Playables.PlayableExtensions.md) methods with AnimatorControllerPlayable objects.

### Static Properties

| Property | Description |
| --- | --- |
| [Null](Animations.AnimatorControllerPlayable.Null.md) | Returns an invalid AnimatorControllerPlayable. |

### Public Methods

| Method | Description |
| --- | --- |
| [CrossFade](Animations.AnimatorControllerPlayable.CrossFade.md) | Creates a crossfade from the current state to any other state using normalized times. |
| [CrossFadeInFixedTime](Animations.AnimatorControllerPlayable.CrossFadeInFixedTime.md) | Creates a crossfade from the current state to any other state using times in seconds. |
| [GetAnimatorTransitionInfo](Animations.AnimatorControllerPlayable.GetAnimatorTransitionInfo.md) | Returns an AnimatorTransitionInfo with the informations on the current transition. |
| [GetBool](Animations.AnimatorControllerPlayable.GetBool.md) | Returns the value of the given boolean parameter. |
| [GetCurrentAnimatorClipInfo](Animations.AnimatorControllerPlayable.GetCurrentAnimatorClipInfo.md) | Returns an array of all the AnimatorClipInfo in the current state of the given layer. |
| [GetCurrentAnimatorClipInfoCount](Animations.AnimatorControllerPlayable.GetCurrentAnimatorClipInfoCount.md) | Returns the number of AnimatorClipInfo in the current state. |
| [GetCurrentAnimatorStateInfo](Animations.AnimatorControllerPlayable.GetCurrentAnimatorStateInfo.md) | Returns an AnimatorStateInfo with the information on the current state. |
| [GetFloat](Animations.AnimatorControllerPlayable.GetFloat.md) | Returns the value of the given float parameter. |
| [GetInteger](Animations.AnimatorControllerPlayable.GetInteger.md) | Returns the value of the given integer parameter. |
| [GetLayerIndex](Animations.AnimatorControllerPlayable.GetLayerIndex.md) | Returns the index of the layer with the given name. |
| [GetLayerName](Animations.AnimatorControllerPlayable.GetLayerName.md) | Returns the layer name. |
| [GetLayerWeight](Animations.AnimatorControllerPlayable.GetLayerWeight.md) | Returns the weight of the layer at the specified index. |
| [GetNextAnimatorClipInfo](Animations.AnimatorControllerPlayable.GetNextAnimatorClipInfo.md) | Returns an array of all the AnimatorClipInfo in the next state of the given layer. |
| [GetNextAnimatorClipInfoCount](Animations.AnimatorControllerPlayable.GetNextAnimatorClipInfoCount.md) | Returns the number of AnimatorClipInfo in the next state. |
| [GetNextAnimatorStateInfo](Animations.AnimatorControllerPlayable.GetNextAnimatorStateInfo.md) | Returns an AnimatorStateInfo with the information on the next state. |
| [GetParameter](Animations.AnimatorControllerPlayable.GetParameter.md) | See AnimatorController.parameters. |
| [HasState](Animations.AnimatorControllerPlayable.HasState.md) | Returns true if the state exists in this layer, false otherwise. |
| [IsInTransition](Animations.AnimatorControllerPlayable.IsInTransition.md) | Returns true if there is a transition on the given layer, false otherwise. |
| [IsParameterControlledByCurve](Animations.AnimatorControllerPlayable.IsParameterControlledByCurve.md) | Returns true if the parameter is controlled by a curve, false otherwise. |
| [Play](Animations.AnimatorControllerPlayable.Play.md) | Plays a state. |
| [PlayInFixedTime](Animations.AnimatorControllerPlayable.PlayInFixedTime.md) | Plays a state. |
| [ResetControllerState](Animations.AnimatorControllerPlayable.ResetControllerState.md) | Resets the AnimatorController to its default state. |
| [ResetTrigger](Animations.AnimatorControllerPlayable.ResetTrigger.md) | Resets the value of the given trigger parameter. |
| [SetBool](Animations.AnimatorControllerPlayable.SetBool.md) | Sets the value of the given boolean parameter. |
| [SetFloat](Animations.AnimatorControllerPlayable.SetFloat.md) | Send float values to the AnimatorController to affect transitions. |
| [SetInteger](Animations.AnimatorControllerPlayable.SetInteger.md) | Sets the value of the given integer parameter. |
| [SetLayerWeight](Animations.AnimatorControllerPlayable.SetLayerWeight.md) | Sets the weight of the layer at the given index. |
| [SetTrigger](Animations.AnimatorControllerPlayable.SetTrigger.md) | Sets the value of the given trigger parameter. |

### Static Methods

| Method | Description |
| --- | --- |
| [Create](Animations.AnimatorControllerPlayable.Create.md) | Creates an AnimatorControllerPlayable in the PlayableGraph. |
