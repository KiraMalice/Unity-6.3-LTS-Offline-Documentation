---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimationLayerMixerPlayable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimationLayerMixerPlayable.html"
source_sha256: aed36ec94030cc50df91da1512a2c0bfc96777c7fed0a131abb99346e2fbdc3a
---

# AnimationLayerMixerPlayable

struct in
UnityEngine.Animations

/

Implemented in:[UnityEngine.AnimationModule](UnityEngine.AnimationModule.md)

  

Implements interfaces:[IPlayable](Playables.IPlayable.md)

## Declaration

```csharp

```

### Description

An implementation of [IPlayable](Playables.IPlayable.md) that controls an animation layer mixer.

NOTE: You can use [PlayableExtensions](Playables.PlayableExtensions.md) methods with AnimationLayerMixerPlayable objects.

### Static Properties

| Property | Description |
| --- | --- |
| [Null](Animations.AnimationLayerMixerPlayable.Null.md) | Returns an invalid AnimationLayerMixerPlayable. |

### Public Methods

| Method | Description |
| --- | --- |
| [IsLayerAdditive](Animations.AnimationLayerMixerPlayable.IsLayerAdditive.md) | Returns true if the layer is additive, false otherwise. |
| [SetLayerAdditive](Animations.AnimationLayerMixerPlayable.SetLayerAdditive.md) | Specifies whether a layer is additive or not. Additive layers blend with previous layers. |
| [SetLayerMaskFromAvatarMask](Animations.AnimationLayerMixerPlayable.SetLayerMaskFromAvatarMask.md) | Sets the mask for the current layer. |

### Static Methods

| Method | Description |
| --- | --- |
| [Create](Animations.AnimationLayerMixerPlayable.Create.md) | Creates an AnimationLayerMixerPlayable in the PlayableGraph. |
