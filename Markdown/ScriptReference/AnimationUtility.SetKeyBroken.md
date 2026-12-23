---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationUtility.SetKeyBroken.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationUtility.SetKeyBroken.html"
source_sha256: 64a81afada7e826303fc4884a1e2ae3a205635ee1b900faeccce347e9e38a4fb
---

# [AnimationUtility](AnimationUtility.md).SetKeyBroken

## Declaration

```csharp
public static void SetKeyBroken(AnimationCurve curve,
int index,
bool broken);
```

### Parameters

| Parameter | Description |
| --- | --- |
| curve | The curve to modify. |
| index | Keyframe index. |
| broken | Broken flag. |

### Description

Change the specified keyframe broken tangent flag.

The keyframe broken flag will be used by the Curve Editor to generate tangents automatically. Changing the broken flag here will also recalculate [Keyframe.inTangent](Keyframe-inTangent.md) and [Keyframe.outTangent](Keyframe-outTangent.md).  
  
Additional resources: [AnimationUtility.SetKeyLeftTangentMode](AnimationUtility.SetKeyLeftTangentMode.md), [AnimationUtility.SetKeyRightTangentMode](AnimationUtility.SetKeyRightTangentMode.md).
