---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.VectorGraphics.VectorUtils.IntersectLines.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.VectorGraphics.VectorUtils.IntersectLines.html"
source_sha256: a349d74245111ceb5f7b27422c342e5b556c5924d97aceaaae75ec4a413733b2
---

# [VectorUtils](Unity.VectorGraphics.VectorUtils.md).IntersectLines

## Declaration

```csharp
public static Vector2 IntersectLines(Vector2 line1Pt1,
Vector2 line1Pt2,
Vector2 line2Pt1,
Vector2 line2Pt2);
```

### Parameters

| Parameter | Description |
| --- | --- |
| line1Pt1 | The first point of the first line |
| line1Pt2 | The second point of the first line |
| line2Pt1 | The first point of the second line |
| line2Pt2 | The second point of the second line |

### Returns

**Vector2**
The intersection point, or (float.PositiveInfinity, float.PositiveInfinity) if the lines are parallel

### Description

Finds the intersection between two infinite lines
