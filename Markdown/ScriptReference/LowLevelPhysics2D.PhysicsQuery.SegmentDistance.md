---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsQuery.SegmentDistance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsQuery.SegmentDistance.html"
source_sha256: 59b862cf945d001d1dfcb8d8bdc95bda2ed196a99c815f4c574464c9a5be22f6
---

# [PhysicsQuery](LowLevelPhysics2D.PhysicsQuery.md).SegmentDistance

## Declaration

```csharp
public static LowLevelPhysics2D.PhysicsQuery.SegmentDistanceResult SegmentDistance(LowLevelPhysics2D.SegmentGeometry geometryA,
LowLevelPhysics2D.PhysicsTransform transformA,
LowLevelPhysics2D.SegmentGeometry geometryB,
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

**SegmentDistanceResult**
The segment distance results.

### Description

Calculate the distance and closest points between two segments.
