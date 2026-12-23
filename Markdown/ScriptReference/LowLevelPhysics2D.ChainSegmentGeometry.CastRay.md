---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.ChainSegmentGeometry.CastRay.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.ChainSegmentGeometry.CastRay.html"
source_sha256: 2c785651407597efded98423a9b21fadd9027e545800bcc13fee1fba912d7e62
---

# [ChainSegmentGeometry](LowLevelPhysics2D.ChainSegmentGeometry.md).CastRay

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
