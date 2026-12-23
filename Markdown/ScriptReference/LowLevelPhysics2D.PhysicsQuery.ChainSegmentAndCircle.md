---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsQuery.ChainSegmentAndCircle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsQuery.ChainSegmentAndCircle.html"
source_sha256: 21cc86017daf3ce4c8ffe84c4a757688abd15e1b4b957dc9f9732b6d1f545610
---

# [PhysicsQuery](LowLevelPhysics2D.PhysicsQuery.md).ChainSegmentAndCircle

## Declaration

```csharp
public static LowLevelPhysics2D.PhysicsShape.ContactManifold ChainSegmentAndCircle(LowLevelPhysics2D.ChainSegmentGeometry geometryA,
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

Check the intersection between ChainSegment and Circle geometries.
