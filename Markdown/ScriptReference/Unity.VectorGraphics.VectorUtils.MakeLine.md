---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.VectorGraphics.VectorUtils.MakeLine.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.VectorGraphics.VectorUtils.MakeLine.html"
source_sha256: 626be69d6136b2e50d367cd34eb2d2ed64f4487722646f6b6037882851efeccd
---

# [VectorUtils](Unity.VectorGraphics.VectorUtils.md).MakeLine

## Declaration

```csharp
public static Unity.VectorGraphics.BezierSegment MakeLine(Vector2 from,
Vector2 to);
```

### Parameters

| Parameter | Description |
| --- | --- |
| from | The starting position of the line segment |
| to | The ending position of the line segment |

### Returns

**BezierSegment**
A straight line BezierSegment

### Description

Builds a line segment.

The control points are spaced out equally to maintain a constant speed on t
