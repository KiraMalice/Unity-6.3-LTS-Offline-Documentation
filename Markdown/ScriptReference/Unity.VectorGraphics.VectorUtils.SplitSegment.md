---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.VectorGraphics.VectorUtils.SplitSegment.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.VectorGraphics.VectorUtils.SplitSegment.html"
source_sha256: c5b427fb47c72b988efcba2bd590fca222dd1b32f4be2c8df613995a7823392a
---

# [VectorUtils](Unity.VectorGraphics.VectorUtils.md).SplitSegment

## Declaration

```csharp
public static void SplitSegment(Unity.VectorGraphics.BezierSegment segment,
float t,
out Unity.VectorGraphics.BezierSegment b1,
out Unity.VectorGraphics.BezierSegment b2);
```

### Parameters

| Parameter | Description |
| --- | --- |
| segment | The curve segment to split |
| t | The parametric location at which the segment will be split |
| b1 | The output of the first segment |
| b2 | The output of the second segment |

### Description

Splits a curve segment at a given parametric location.
