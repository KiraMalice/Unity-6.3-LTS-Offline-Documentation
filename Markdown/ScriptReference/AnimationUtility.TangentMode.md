---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationUtility.TangentMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationUtility.TangentMode.html"
source_sha256: dfc77e8a5f68f9bb643fa966efb549eb721a1e3d72ee45c5394553630a5dac46
---

# TangentMode

enumeration

## Declaration

```csharp

```

### Description

The TangentMode option for each [Keyframe](Keyframe.md).

The Curve Editor uses the TangentMode to calculate [Keyframe.inTangent](Keyframe-inTangent.md) and [Keyframe.outTangent](Keyframe-outTangent.md).  
  
Additional resources: [AnimationUtility.SetKeyRightTangentMode](AnimationUtility.SetKeyRightTangentMode.md), [AnimationUtility.SetKeyLeftTangentMode](AnimationUtility.SetKeyLeftTangentMode.md), [AnimationUtility.SetKeyBroken](AnimationUtility.SetKeyBroken.md).

### Properties

| Property | Description |
| --- | --- |
| [Free](AnimationUtility.TangentMode.Free.md) | The tangent can be freely set by dragging the tangent handle. |
| [Auto](AnimationUtility.TangentMode.Auto.md) | The tangents are automatically set to make the curve go smoothly through the key. |
| [Linear](AnimationUtility.TangentMode.Linear.md) | The tangent points towards the neighboring key. |
| [Constant](AnimationUtility.TangentMode.Constant.md) | The curve retains a constant value between two keys. |
| [ClampedAuto](AnimationUtility.TangentMode.ClampedAuto.md) | The tangents are automatically set to make the curve go smoothly through the key. |
