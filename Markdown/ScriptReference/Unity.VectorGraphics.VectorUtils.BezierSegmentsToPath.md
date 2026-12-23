---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.VectorGraphics.VectorUtils.BezierSegmentsToPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.VectorGraphics.VectorUtils.BezierSegmentsToPath.html"
source_sha256: a4bef4857fb3c19d8cd64cc3b2021675c8b6bd4b3349f2cd999c8ac463eda608
---

# [VectorUtils](Unity.VectorGraphics.VectorUtils.md).BezierSegmentsToPath

## Declaration

```csharp
public static BezierPathSegment[] BezierSegmentsToPath(BezierSegment[] segments);
```

### Parameters

| Parameter | Description |
| --- | --- |
| segments | An array of BezierSegment |

### Returns

**BezierPathSegment[]**
An array of path segments

### Description

Converts an array of BezierSegments into a connected path.

If two consecutive segments are disconnected, a straight line will be added between the two endpoints.
