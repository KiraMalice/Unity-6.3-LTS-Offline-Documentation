---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.VectorGraphics.VectorUtils.BezierSegmentToPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.VectorGraphics.VectorUtils.BezierSegmentToPath.html"
source_sha256: 2891e1cb17e41430033b679b4f16fa693b70d2ca99bcbb8c5a69110c2a6cc30b
---

# [VectorUtils](Unity.VectorGraphics.VectorUtils.md).BezierSegmentToPath

## Declaration

```csharp
public static BezierPathSegment[] BezierSegmentToPath(Unity.VectorGraphics.BezierSegment segment);
```

### Parameters

| Parameter | Description |
| --- | --- |
| segment | The BezierSegment |

### Returns

**BezierPathSegment[]**
An array of two path segments

### Description

Convert a segments into a path.

The second path segment will hold the ending position of the curve.
