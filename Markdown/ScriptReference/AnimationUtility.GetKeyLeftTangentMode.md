---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationUtility.GetKeyLeftTangentMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationUtility.GetKeyLeftTangentMode.html"
source_sha256: 985a997e2a678780c5cdd15d49283cfc1a2484c17f515d2360f477c4aed03f7d
---

# [AnimationUtility](AnimationUtility.md).GetKeyLeftTangentMode

## Declaration

```csharp
public static AnimationUtility.TangentMode GetKeyLeftTangentMode(AnimationCurve curve,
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

Retrieves the left tangent mode of the keyframe at a specific index.

The Curve Editor uses the keyframe tangent mode to automatically generate tangents.  
  
Additional resources: [AnimationUtility.GetKeyRightTangentMode](AnimationUtility.GetKeyRightTangentMode.md), [AnimationUtility.GetKeyBroken](AnimationUtility.GetKeyBroken.md).
