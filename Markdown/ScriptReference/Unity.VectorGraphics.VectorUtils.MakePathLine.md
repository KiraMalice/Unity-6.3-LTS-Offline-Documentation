---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.VectorGraphics.VectorUtils.MakePathLine.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.VectorGraphics.VectorUtils.MakePathLine.html"
source_sha256: 928ea797f15a54c0211b7279d8a53432fe7998c411c4c83f67271eea144b7ec3
---

# [VectorUtils](Unity.VectorGraphics.VectorUtils.md).MakePathLine

## Declaration

```csharp
public static BezierPathSegment[] MakePathLine(Vector2 from,
Vector2 to);
```

### Parameters

| Parameter | Description |
| --- | --- |
| from | The starting position of the line segment |
| to | The ending position of the line segment |

### Returns

**BezierPathSegment[]**
A BezierPathSegment array of two elements, configured in a straight line

### Description

Builds a line path segment.

The control points are spaced out equally to maintain a constant speed on t
