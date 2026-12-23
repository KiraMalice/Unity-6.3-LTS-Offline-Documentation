---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationClip.SampleAnimation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationClip.SampleAnimation.html"
source_sha256: 83c2155491698fe08a08bf940b1d7adca26ef74de200d3ad8acd80c14bf31061
---

# [AnimationClip](AnimationClip.md).SampleAnimation

[Switch to Manual](../Manual/class-AnimationClip.md "Go to AnimationClip Component in the Manual")

## Declaration

```csharp
public void SampleAnimation(GameObject go,
float time);
```

### Parameters

| Parameter | Description |
| --- | --- |
| go | The animated game object. |
| time | The time to sample an animation. |

### Description

Samples an animation at a given time for any animated properties.

It is recommended to use the [Animation](Animation.md) interface instead for performance reasons.
This will sample `animation` at the given `time`.
Any component properties that are animated in the clip will be replaced with the sampled value.
Most of the time you want to use [Animation.Play](Animation.Play.md) instead. SampleAnimation is useful when you need to jump between frames in an unordered way or
based on some special input.  
  
Additional resources: [Animation](Animation.md).
