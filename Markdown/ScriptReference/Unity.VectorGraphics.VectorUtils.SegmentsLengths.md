---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.VectorGraphics.VectorUtils.SegmentsLengths.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.VectorGraphics.VectorUtils.SegmentsLengths.html"
source_sha256: 2210aca31e040cda8e70d9ada6de4dad98b488ff1558f44d58d828cdac028b32
---

# [VectorUtils](Unity.VectorGraphics.VectorUtils.md).SegmentsLengths

## Declaration

```csharp
public static float[] SegmentsLengths(IList<BezierPathSegment> segments,
bool closed,
float precision);
```

### Parameters

| Parameter | Description |
| --- | --- |
| segments | The segments on which to compute the lengths |
| closed | A boolean indicating if the length of the segment joining the first and last points should be computed |
| precision | The precision of the lengths computation |

### Returns

**float[]**
An array containing the lenghts of the segments

### Description

Computes the individual lengths of a segment chain.
