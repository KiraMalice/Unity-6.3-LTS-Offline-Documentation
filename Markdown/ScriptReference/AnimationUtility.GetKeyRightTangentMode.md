---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationUtility.GetKeyRightTangentMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationUtility.GetKeyRightTangentMode.html"
source_sha256: 7892dd7a38d8579792803e040d08b2c69ff216ce3e45bb89305e2ec771f488a0
---

# [AnimationUtility](AnimationUtility.md).GetKeyRightTangentMode

## Declaration

```csharp
public static AnimationUtility.TangentMode GetKeyRightTangentMode(AnimationCurve curve,
int index);
```

### Parameters

| Parameter | Description |
| --- | --- |
| curve | Curve to query. |
| index | Keyframe index. |

### Returns

**TangentMode**
Returns the tangent mode.

### Description

Retrieves the right tangent mode of the keyframe at a specific index.

The Curve Editor uses the keyframe tangent mode to automatically generate tangents.  
  
Additional resources: [AnimationUtility.GetKeyLeftTangentMode](AnimationUtility.GetKeyLeftTangentMode.md), [AnimationUtility.GetKeyBroken](AnimationUtility.GetKeyBroken.md).
