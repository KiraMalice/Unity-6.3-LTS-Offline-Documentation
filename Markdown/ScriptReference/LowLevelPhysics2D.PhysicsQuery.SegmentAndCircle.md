---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsQuery.SegmentAndCircle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsQuery.SegmentAndCircle.html"
source_sha256: cd6655aea1c460e2bc2c5ed3449065b4c4fd553582cde2441106e4cbdef8abea
---

# [PhysicsQuery](LowLevelPhysics2D.PhysicsQuery.md).SegmentAndCircle

## Declaration

```csharp
public static LowLevelPhysics2D.PhysicsShape.ContactManifold SegmentAndCircle(LowLevelPhysics2D.SegmentGeometry geometryA,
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

Check the intersection between Segment and Circle geometries.
