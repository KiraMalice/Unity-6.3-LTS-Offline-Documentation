---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ContactFilter2D-minNormalAngle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ContactFilter2D-minNormalAngle.html"
source_sha256: 005ea3cd645bd9d70dd99426c73bbadd9393d02fbf88fd45e81e120e22ec06b4
---

# [ContactFilter2D](ContactFilter2D.md).minNormalAngle

## Declaration

```csharp
public float minNormalAngle;
```

### Description

Sets the contact filter to filter the results to only include contacts with collision normal angles that are greater than this angle.

This is only used if [useNormalAngle](ContactFilter2D-useNormalAngle.md) is true. If the `minNormalAngle` is set to -[Mathf.Infinity](Mathf.Infinity.md) or [Mathf.Infinity](Mathf.Infinity.md) then the lowest possible angle is used.  
  
Additional resources: [ContactPoint2D.normal](ContactPoint2D-normal.md).
