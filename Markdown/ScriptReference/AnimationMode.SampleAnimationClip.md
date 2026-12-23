---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationMode.SampleAnimationClip.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationMode.SampleAnimationClip.html"
source_sha256: 10719087683765eca2f028d5f37a72750d50ec21f5082a79ed772266f0739d7e
---

# [AnimationMode](AnimationMode.md).SampleAnimationClip

## Declaration

```csharp
public static void SampleAnimationClip(GameObject gameObject,
AnimationClip clip,
float time);
```

### Parameters

| Parameter | Description |
| --- | --- |
| gameObject | The root [GameObject](GameObject.md) for the animation. |
| clip | The [AnimationClip](AnimationClip.md) to sample. |
| time | The time at which to sample. |

### Returns

**void**
Returns true when the Editor is in Animation mode. Returns false otherwise.

### Description

Samples the [AnimationClip](AnimationClip.md) for the [GameObject](GameObject.md) and also records modified properties when in Animation mode.

If this method returns true, you can use [SampleAnimationClip](AnimationMode.SampleAnimationClip.md) to animate the attached object.  
  
**Note:** The script example for [AnimationMode](AnimationMode.md) demonstrates how to use [InAnimationMode](AnimationMode.InAnimationMode.md).
