---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.VectorGraphics.VectorUtils.MakeArc.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.VectorGraphics.VectorUtils.MakeArc.html"
source_sha256: e708f58cb70c7025d0a80d5bf82d08521e7bce482a99ee5ffe0ebdc2fb3dea68
---

# [VectorUtils](Unity.VectorGraphics.VectorUtils.md).MakeArc

## Declaration

```csharp
public static BezierPathSegment[] MakeArc(Vector2 center,
float startAngleRads,
float sweepAngleRads,
float radius);
```

### Parameters

| Parameter | Description |
| --- | --- |
| center | The center of the arc |
| startAngleRads | The starting angle of the arc, in radians |
| sweepAngleRads | The "length" of the arc, in radians |
| radius | The radius of the arc |

### Returns

**BezierPathSegment[]**
An array of up to four BezierSegments holding the arc

### Description

Approximates a circle arc with up to 4 segments.
