---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RectInt-allPositionsWithin.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RectInt-allPositionsWithin.html"
source_sha256: 4d40f950875d26e054286e4948eb96ed53f748f0bbcc52da64ddd3bef427b8d0
---

# [RectInt](RectInt.md).allPositionsWithin

## Declaration

```csharp
public RectInt.PositionEnumerator allPositionsWithin;
```

### Description

A RectInt.PositionCollection that contains all positions within the [RectInt](RectInt.md).

Positions within the RectInt are not inclusive of the positions on the upper limits of the RectInt. This iterator will only return positions of size greater than zero for each axis.
