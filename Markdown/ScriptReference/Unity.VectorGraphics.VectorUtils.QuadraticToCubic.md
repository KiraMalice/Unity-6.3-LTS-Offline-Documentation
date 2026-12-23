---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.VectorGraphics.VectorUtils.QuadraticToCubic.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.VectorGraphics.VectorUtils.QuadraticToCubic.html"
source_sha256: d9c549495305d79cf95109573074b666e404d51ad5d09f795f805bcd16f8c624
---

# [VectorUtils](Unity.VectorGraphics.VectorUtils.md).QuadraticToCubic

## Declaration

```csharp
public static Unity.VectorGraphics.BezierSegment QuadraticToCubic(Vector2 p0,
Vector2 p1,
Vector2 p2);
```

### Parameters

| Parameter | Description |
| --- | --- |
| p0 | The starting position of the quadratic segment |
| p1 | The control position of the quadratic segment |
| p2 | The ending position of the quadratic segment |

### Returns

**BezierSegment**
The resulting BezierSegment

### Description

Converts a quadratic bezier to a cubic bezier
