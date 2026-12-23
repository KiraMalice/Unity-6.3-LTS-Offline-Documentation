---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsQuery.CircleAndCircle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsQuery.CircleAndCircle.html"
source_sha256: 08d96068d3154beb777e7b12cef0cb541400a2d72732ad64d08539e4939960d0
---

# [PhysicsQuery](LowLevelPhysics2D.PhysicsQuery.md).CircleAndCircle

## Declaration

```csharp
public static LowLevelPhysics2D.PhysicsShape.ContactManifold CircleAndCircle(LowLevelPhysics2D.CircleGeometry geometryA,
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

Check the intersection between Circle and Circle geometries.
