---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationState.html"
source_sha256: d1aa884d00f339bc69fbdf9599000a0a54fc4df607ab3699505f911634d11d5f
---

# AnimationState

class in
UnityEngine

/

Implemented in:[UnityEngine.AnimationModule](UnityEngine.AnimationModule.md)

## Declaration

```csharp

```

### Description

The AnimationState gives full control over animation blending.

In most cases the [Animation](Animation.md) interface is sufficient and easier to use.
Use the AnimationState if you need full control over the animation blending any playback process.  
  
The AnimationState interface allows you to modify speed, weight, time and layers while any animation is playing.
You can also setup animation mixing and wrapMode.  
  
The Animation.

### Properties

| Property | Description |
| --- | --- |
| [blendMode](AnimationState-blendMode.md) | Which blend mode should be used? |
| [clip](AnimationState-clip.md) | The clip that is being played by this animation state. |
| [enabled](AnimationState-enabled.md) | Enables / disables the animation. |
| [length](AnimationState-length.md) | The length of the animation clip in seconds. |
| [name](AnimationState-name.md) | The name of the animation. |
| [normalizedSpeed](AnimationState-normalizedSpeed.md) | The normalized playback speed. |
| [normalizedTime](AnimationState-normalizedTime.md) | Normalized time of the State. |
| [speed](AnimationState-speed.md) | The playback speed of the animation. 1 is normal playback speed. |
| [time](AnimationState-time.md) | The current time of the animation. |
| [weight](AnimationState-weight.md) | The weight of animation. |
| [wrapMode](AnimationState-wrapMode.md) | Wrapping mode of the animation. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddMixingTransform](AnimationState.AddMixingTransform.md) | Adds a transform which should be animated. This allows you to reduce the number of animations you have to create. |
| [RemoveMixingTransform](AnimationState.RemoveMixingTransform.md) | Removes a transform which should be animated. |
