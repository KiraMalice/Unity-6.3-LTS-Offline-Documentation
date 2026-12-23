---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationUtility.SetKeyRightTangentMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationUtility.SetKeyRightTangentMode.html"
source_sha256: 1db4304517f3c99467974d14c6c3c38dc671ba658c1d401f3f9defc7e6c2176e
---

# [AnimationUtility](AnimationUtility.md).SetKeyRightTangentMode

## Declaration

```csharp
public static void SetKeyRightTangentMode(AnimationCurve curve,
int index,
AnimationUtility.TangentMode tangentMode);
```

### Parameters

| Parameter | Description |
| --- | --- |
| curve | The curve to modify. |
| index | Keyframe index. |
| tangentMode | Tangent mode. |

### Description

Change the specified keyframe tangent mode.

The keyframe tangent mode will be used by the Curve Editor to generate tangents automatically. Changing the tangent mode here will also recalculate [Keyframe.inTangent](Keyframe-inTangent.md) and [Keyframe.outTangent](Keyframe-outTangent.md).  
  
Additional resources: [AnimationUtility.SetKeyLeftTangentMode](AnimationUtility.SetKeyLeftTangentMode.md), [AnimationUtility.SetKeyBroken](AnimationUtility.SetKeyBroken.md).
