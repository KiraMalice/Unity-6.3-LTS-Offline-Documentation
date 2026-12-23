---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationMode.StopAnimationMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationMode.StopAnimationMode.html"
source_sha256: e28fd4ed6d4f10108a0abd8af472c4a59253fb1b53a5a2c4b043a06f5189f8e7
---

# [AnimationMode](AnimationMode.md).StopAnimationMode

## Declaration

```csharp
public static void StopAnimationMode();
```

## Declaration

```csharp
public static void StopAnimationMode(AnimationModeDriver driver);
```

### Parameters

| Parameter | Description |
| --- | --- |
| driver | An [AnimationModeDriver](AnimationModeDriver.md) object must be specified if one was specified when the Animation mode was started ([StartAnimationMode](AnimationMode.StartAnimationMode.md).) |

### Description

Stops the Animation mode and reverts any properties that were animated while in Animation mode.

When in Animation mode, property animations are stored by calling the AnimationMode.SampleClip or [AnimationMode.AddPropertyModification](AnimationMode.AddPropertyModification.md) methods. This method, [StopAnimationMode](AnimationMode.StopAnimationMode.md), reverts these property animations.
