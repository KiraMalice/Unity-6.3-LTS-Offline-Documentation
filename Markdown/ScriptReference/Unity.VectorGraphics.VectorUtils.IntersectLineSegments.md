---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.VectorGraphics.VectorUtils.IntersectLineSegments.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.VectorGraphics.VectorUtils.IntersectLineSegments.html"
source_sha256: c3740d22c03b2663f871ad1d8cdb3f1a70713fb3cef898973030e4b80feea372
---

# [VectorUtils](Unity.VectorGraphics.VectorUtils.md).IntersectLineSegments

## Declaration

```csharp
public static Vector2 IntersectLineSegments(Vector2 line1Pt1,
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

Finds the intersection between two line segments
