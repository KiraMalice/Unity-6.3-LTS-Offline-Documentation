---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationUtility.GetKeyBroken.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationUtility.GetKeyBroken.html"
source_sha256: ad34f79d06835014dd4af5f4d46b9e40c831a7122bbce8b9929cb368de710304
---

# [AnimationUtility](AnimationUtility.md).GetKeyBroken

## Declaration

```csharp
public static bool GetKeyBroken(AnimationCurve curve,
int index);
```

### Parameters

| Parameter | Description |
| --- | --- |
| curve | Curve to query. |
| index | Keyframe index. |

### Returns

**bool**
Broken flag at specified index.

### Description

Retrieves the broken tangent flag for a specfic keyframe.

The Curve Editor uses the keyframe broken flag to automatically generate tangents.  
  
Additional resources: [AnimationUtility.GetKeyLeftTangentMode](AnimationUtility.GetKeyLeftTangentMode.md), [AnimationUtility.GetKeyRightTangentMode](AnimationUtility.GetKeyRightTangentMode.md).
