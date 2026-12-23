---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ContactFilter2D-useOutsideNormalAngle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ContactFilter2D-useOutsideNormalAngle.html"
source_sha256: 02a1db7592c184c97511e089ca850e54023f5a2b1272d4d4dfc513b18a3992d6
---

# [ContactFilter2D](ContactFilter2D.md).useOutsideNormalAngle

## Declaration

```csharp
public bool useOutsideNormalAngle;
```

### Description

Sets the contact filter to filter within the [minNormalAngle](ContactFilter2D-minNormalAngle.md) and [maxNormalAngle](ContactFilter2D-maxNormalAngle.md) range, or outside that range.

[useOutsideNormalAngle](ContactFilter2D-useOutsideNormalAngle.md) uses the range between [minNormalAngle](ContactFilter2D-minNormalAngle.md) and [maxNormalAngle](ContactFilter2D-maxNormalAngle.md) to filter the normal angle.
Set `useOutsideNormalAngle` to true to only return normal angle outside that range.
Set `useOutsideNormalAngle` to false to only return normal angle within that range. It is false by default.  
  
Additional resources: [minNormalAngle](ContactFilter2D-minNormalAngle.md), [maxNormalAngle](ContactFilter2D-maxNormalAngle.md) & [useNormalAngle](ContactFilter2D-useNormalAngle.md).
