---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Quaternion.LerpUnclamped.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Quaternion.LerpUnclamped.html"
source_sha256: 6ef7fa4cc488fec2284c1958678d3ce9ab839b63250552a9fd7b3e10a5186cd2
---

# [Quaternion](Quaternion.md).LerpUnclamped

[Switch to Manual](../Manual/class-Quaternion.md "Go to Quaternion Component in the Manual")

## Declaration

```csharp
public static Quaternion LerpUnclamped(Quaternion a,
Quaternion b,
float t);
```

### Description

Interpolates between `a` and `b` by `t` and normalizes the result afterwards. The parameter `t` is not clamped.

This is faster than Slerp but looks worse if the rotations are far apart.  
  
Additional resources: [Lerp](Quaternion.Lerp.md), [SlerpUnclamped](Quaternion.SlerpUnclamped.md).
