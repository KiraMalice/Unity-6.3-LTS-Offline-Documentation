---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsQuery.PolygonAndPolygon.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsQuery.PolygonAndPolygon.html"
source_sha256: ac1d35eaaf617098650fdae469808ebe9492172bdfd4afd4dc353fd21f8401bb
---

# [PhysicsQuery](LowLevelPhysics2D.PhysicsQuery.md).PolygonAndPolygon

## Declaration

```csharp
public static LowLevelPhysics2D.PhysicsShape.ContactManifold PolygonAndPolygon(LowLevelPhysics2D.PolygonGeometry geometryA,
LowLevelPhysics2D.PhysicsTransform transformA,
LowLevelPhysics2D.PolygonGeometry geometryB,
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

Check the intersection between Polygon and Polygon geometries.
