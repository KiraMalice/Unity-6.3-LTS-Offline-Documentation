---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.VectorGraphics.VectorUtils.FindBezierLineIntersections.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.VectorGraphics.VectorUtils.FindBezierLineIntersections.html"
source_sha256: 0823e97a3365c3a9543de4e66643cb01beaa2af25e9140cf11c4f7eba7b5a7af
---

# [VectorUtils](Unity.VectorGraphics.VectorUtils.md).FindBezierLineIntersections

## Declaration

```csharp
public static float[] FindBezierLineIntersections(Unity.VectorGraphics.BezierSegment segment,
Vector2 p0,
Vector2 p1);
```

### Parameters

| Parameter | Description |
| --- | --- |
| segment | The curve segment |
| p0 | The first point |
| p1 | The second point |

### Returns

**float[]**
Returns the Bezier's 't' parametric values where the line p0-p1 intersects the segment, up to 3 values

### Description

Find the intersections (up to three) between a line and a curve segment.
