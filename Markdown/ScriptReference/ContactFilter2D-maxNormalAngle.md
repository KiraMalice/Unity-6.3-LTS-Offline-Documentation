---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ContactFilter2D-maxNormalAngle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ContactFilter2D-maxNormalAngle.html"
source_sha256: 59ada9a0a2600aa6bf14a6a96b9483ce6b01cce32ded99cf2561b9ef29951670
---

# [ContactFilter2D](ContactFilter2D.md).maxNormalAngle

## Declaration

```csharp
public float maxNormalAngle;
```

### Description

Sets the contact filter to filter the results to only include contacts with collision normal angles that are less than this angle.

This is only used if [useNormalAngle](ContactFilter2D-useNormalAngle.md) is true. If the `maxNormalAngle` is set to -[Mathf.Infinity](Mathf.Infinity.md) or [Mathf.Infinity](Mathf.Infinity.md) then the highest possible angle is used.  
  
Additional resources: [ContactPoint2D.normal](ContactPoint2D-normal.md).
