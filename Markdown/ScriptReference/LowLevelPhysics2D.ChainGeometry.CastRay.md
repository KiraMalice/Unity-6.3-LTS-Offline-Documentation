---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.ChainGeometry.CastRay.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.ChainGeometry.CastRay.html"
source_sha256: fea4ae790c9e12f29bccf54f32271d242c9cf3266b4ce84e243847903167ba43
---

# [ChainGeometry](LowLevelPhysics2D.ChainGeometry.md).CastRay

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
