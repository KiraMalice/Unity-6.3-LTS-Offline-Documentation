---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsQuery.ChainSegmentAndCapsule.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsQuery.ChainSegmentAndCapsule.html"
source_sha256: 7101b7ada85df279a375f944077562790bad56be720ba9d385144201c76f7b8d
---

# [PhysicsQuery](LowLevelPhysics2D.PhysicsQuery.md).ChainSegmentAndCapsule

## Declaration

```csharp
public static LowLevelPhysics2D.PhysicsShape.ContactManifold ChainSegmentAndCapsule(LowLevelPhysics2D.ChainSegmentGeometry geometryA,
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

Check the intersection between ChainSegment and Capsule geometries.
