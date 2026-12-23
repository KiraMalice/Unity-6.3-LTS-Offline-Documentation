---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsQuery.CapsuleAndCapsule.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsQuery.CapsuleAndCapsule.html"
source_sha256: 460a56f4d5a5d6594177f107bfaa86895715444da0d34503774d060a20cc454c
---

# [PhysicsQuery](LowLevelPhysics2D.PhysicsQuery.md).CapsuleAndCapsule

## Declaration

```csharp
public static LowLevelPhysics2D.PhysicsShape.ContactManifold CapsuleAndCapsule(LowLevelPhysics2D.CapsuleGeometry geometryA,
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

Check the intersection between Capsule and Capsule geometries.
