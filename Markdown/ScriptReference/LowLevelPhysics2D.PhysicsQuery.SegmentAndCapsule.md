---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsQuery.SegmentAndCapsule.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsQuery.SegmentAndCapsule.html"
source_sha256: 0760ac70ce05c55de4c3ab06a84767f7011b9162167c91202ad001695b86b6b0
---

# [PhysicsQuery](LowLevelPhysics2D.PhysicsQuery.md).SegmentAndCapsule

## Declaration

```csharp
public static LowLevelPhysics2D.PhysicsShape.ContactManifold SegmentAndCapsule(LowLevelPhysics2D.SegmentGeometry geometryA,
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

Check the intersection between Segment and Capsule geometries.
