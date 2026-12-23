---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.CurveFilterOptions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.CurveFilterOptions.html"
source_sha256: 18ba439777e66e1f478e6faf084a712ef6216a86ff70fc3c26399525a913bee8
---

# CurveFilterOptions

struct in
UnityEditor.Animations

## Declaration

```csharp

```

### Description

The keyframe reduction settings for compressing animation curves.

Use the CurveFilterOptions when saving a recording to a clip. A value of 0.5 gives a light compression. Additional resources: [GameObjectRecorder.SaveToClip](Animations.GameObjectRecorder.SaveToClip.md).

### Properties

| Property | Description |
| --- | --- |
| [floatError](Animations.CurveFilterOptions-floatError.md) | The amount the float animation curve is allowed to deviate from its original curve. This amount is expressed as a percentage: a positive value between 0 and 100. |
| [keyframeReduction](Animations.CurveFilterOptions-keyframeReduction.md) | Whether to apply keyframe reduction. |
| [positionError](Animations.CurveFilterOptions-positionError.md) | The amount the position animation curve is allowed to deviate from its original curve. This amount is expressed as a percentage: a positive value between 0 and 100. |
| [rotationError](Animations.CurveFilterOptions-rotationError.md) | The amount the rotation animation curve is allowed to deviate from its original curve. This amount is expressed as a number of degrees. It should be a positive value between 0 and 180. |
| [scaleError](Animations.CurveFilterOptions-scaleError.md) | The amount the scale animation curve is allowed to deviate from its original curve. This amount is expressed as a percentage: a positive value between 0 and 100. |
| [unrollRotation](Animations.CurveFilterOptions-unrollRotation.md) | Whether to apply rotation unrolling. This option is enabled by default. |
