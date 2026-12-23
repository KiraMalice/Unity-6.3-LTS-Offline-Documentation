---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsQuery.PolygonAndCapsule.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsQuery.PolygonAndCapsule.html"
source_sha256: 79061e08343b6f87b3d4df5f0aaa9b6c5080ed1864781f22e6c83b4e04a356e6
---

# [PhysicsQuery](LowLevelPhysics2D.PhysicsQuery.md).PolygonAndCapsule

## Declaration

```csharp
public static LowLevelPhysics2D.PhysicsShape.ContactManifold PolygonAndCapsule(LowLevelPhysics2D.PolygonGeometry geometryA,
LowLevelPhysics2D.PhysicsTransform transformA,
LowLevelPhysics2D.CapsuleGeometry geometryB,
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

Check the intersection between Polygon and Capsule geometries.
