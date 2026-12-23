---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.VectorGraphics.VectorUtils.SegmentsInPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.VectorGraphics.VectorUtils.SegmentsInPath.html"
source_sha256: ac15e6bdbde94dee1b18ca3d79e1a4139611d0dfd8eb9ea3e8e5dc0fbc7810d1
---

# [VectorUtils](Unity.VectorGraphics.VectorUtils.md).SegmentsInPath

## Declaration

```csharp
public static IEnumerable<BezierSegment> SegmentsInPath(IEnumerable<BezierPathSegment> segments,
bool closed);
```

### Parameters

| Parameter | Description |
| --- | --- |
| segments | The path segments to iterate from |
| closed | Whether to return the segment connecting the last point to the beginning of the path |

### Returns

**IEnumerable<BezierSegment>**
An enumerable of every segments in the path

### Description

Iterates through every segment in a list of path segments.
