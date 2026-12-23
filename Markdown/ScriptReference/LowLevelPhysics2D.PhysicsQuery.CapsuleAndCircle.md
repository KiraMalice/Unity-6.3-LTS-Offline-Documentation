---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsQuery.CapsuleAndCircle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsQuery.CapsuleAndCircle.html"
source_sha256: 98b4e7ceff3810be868075514d8557503f74116494b475a8e569aa636c9f78c6
---

# [PhysicsQuery](LowLevelPhysics2D.PhysicsQuery.md).CapsuleAndCircle

## Declaration

```csharp
public static LowLevelPhysics2D.PhysicsShape.ContactManifold CapsuleAndCircle(LowLevelPhysics2D.CapsuleGeometry geometryA,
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

Check the intersection between Capsule and Circle geometries.
