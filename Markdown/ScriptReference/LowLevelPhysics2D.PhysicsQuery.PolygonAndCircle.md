---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsQuery.PolygonAndCircle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsQuery.PolygonAndCircle.html"
source_sha256: 250bedb4806a349e3622d42ed34519ae393d345c1240af9604509beeddb362ba
---

# [PhysicsQuery](LowLevelPhysics2D.PhysicsQuery.md).PolygonAndCircle

## Declaration

```csharp
public static LowLevelPhysics2D.PhysicsShape.ContactManifold PolygonAndCircle(LowLevelPhysics2D.PolygonGeometry geometryA,
LowLevelPhysics2D.PhysicsTransform transformA,
LowLevelPhysics2D.CircleGeometry geometryB,
LowLevelPhysics2D.PhysicsTransform transformB);
```

### Parameters

| Parameter | Description |
| --- | --- |
| geometryA | The first geometry to use. |
| transformA | The transform used to specify where the first geometry is positioned. |
| geometryB | The second geometry to use. |
| transformB | The transform used to specify where the second geometry is positioned. |

### Returns

**ContactManifold**
The contact manifold fully detailing the intersection.

### Description

Check the intersection between Polygon and Circle geometries.
