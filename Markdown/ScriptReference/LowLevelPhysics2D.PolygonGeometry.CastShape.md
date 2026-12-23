---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PolygonGeometry.CastShape.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PolygonGeometry.CastShape.html"
source_sha256: d6389da6fe6618c492c25b500e44b60ff923e52ece2e6698cc659d355cf3ac6d
---

# [PolygonGeometry](LowLevelPhysics2D.PolygonGeometry.md).CastShape

## Declaration

```csharp
public LowLevelPhysics2D.PhysicsQuery.CastResult CastShape(LowLevelPhysics2D.PhysicsQuery.CastShapeInput input);
```

### Parameters

| Parameter | Description |
| --- | --- |
| input | The cast shape input used to check for intersection. |

### Returns

**CastResult**
The results of the intersection test.

### Description

Calculate if a cast shape intersects the geometry.
Initially touching shapes are treated as a miss. You should check for overlap first if initial overlap is required.
See [CastShapeInput](LowLevelPhysics2D.PhysicsQuery.CastShapeInput.md) and [CastResult](LowLevelPhysics2D.PhysicsQuery.CastResult.md).
