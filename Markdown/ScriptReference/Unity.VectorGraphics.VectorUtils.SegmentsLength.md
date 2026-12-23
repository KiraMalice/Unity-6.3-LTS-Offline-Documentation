---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.VectorGraphics.VectorUtils.SegmentsLength.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.VectorGraphics.VectorUtils.SegmentsLength.html"
source_sha256: ea4ce5541459a991eb30703002f21d8072d8035edf2a2239adc65679eb2110db
---

# [VectorUtils](Unity.VectorGraphics.VectorUtils.md).SegmentsLength

## Declaration

```csharp
public static float SegmentsLength(IList<BezierPathSegment> segments,
bool closed,
float precision);
```

### Parameters

| Parameter | Description |
| --- | --- |
| segments | The curve segments on which to evaluate the length |
| closed | A boolean indicating if the length of the segment joining the first and last points should be computed |
| precision | The precision of the length computation |

### Returns

**float**
The combined length of the segment chain

### Description

Computes the combined length of a segment chain.
