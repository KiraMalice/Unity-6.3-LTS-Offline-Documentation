---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.SegmentGeometry.CastRay.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.SegmentGeometry.CastRay.html"
source_sha256: 683a4894e8bc9dc624fcbf1b29826192258dbfa0e7f81701eee76a9e51119424
---

# [SegmentGeometry](LowLevelPhysics2D.SegmentGeometry.md).CastRay

## Declaration

```csharp
public LowLevelPhysics2D.PhysicsQuery.CastResult CastRay(LowLevelPhysics2D.PhysicsQuery.CastRayInput castRayInput,
bool oneSided);
```

### Parameters

| Parameter | Description |
| --- | --- |
| castRayInput | The configuration of the ray to cast. |
| oneSided | Whether to treat the segment as having one-sided collision. The "left" side collision is ignored. |

### Returns

**CastResult**
The results of the intersection test.

### Description

Calculate if a world ray intersects the geometry.
See [CastResult](LowLevelPhysics2D.PhysicsQuery.CastResult.md).
