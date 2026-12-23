---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationMode.InAnimationMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationMode.InAnimationMode.html"
source_sha256: a03cea25a72cfd6f349b979a2ce63046b27da4c92da1cafa1c2296cfa64f816a
---

# [AnimationMode](AnimationMode.md).InAnimationMode

## Declaration

```csharp
public static bool InAnimationMode();
```

## Declaration

```csharp
public static bool InAnimationMode(AnimationModeDriver driver);
```

### Parameters

| Parameter | Description |
| --- | --- |
| driver | An [AnimationModeDriver](AnimationModeDriver.md) object that tests if [AnimationMode](AnimationMode.md) has been locked specifically for this driver. |

### Description

Checks whether the Editor is in Animation mode.

[InAnimationMode](AnimationMode.InAnimationMode.md) returns a value of true or false, indicating whether the animation
is being controlled by [AnimationMode](AnimationMode.md). If [InAnimationMode](AnimationMode.InAnimationMode.md) returns `true` then
[SampleAnimationClip](AnimationMode.SampleAnimationClip.md) can be used to animate the attached object.  
  
**Note:** The script example at [AnimationMode](AnimationMode.md) shows how [InAnimationMode](AnimationMode.InAnimationMode.md) can be used.
