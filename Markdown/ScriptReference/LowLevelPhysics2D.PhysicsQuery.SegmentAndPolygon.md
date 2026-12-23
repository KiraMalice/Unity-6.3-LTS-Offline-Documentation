---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsQuery.SegmentAndPolygon.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsQuery.SegmentAndPolygon.html"
source_sha256: d2ed81762102dc514046c7e3fdb5b944a351412dc5ce4af0372b1cdfdfceb91d
---

# [PhysicsQuery](LowLevelPhysics2D.PhysicsQuery.md).SegmentAndPolygon

## Declaration

```csharp
public static LowLevelPhysics2D.PhysicsShape.ContactManifold SegmentAndPolygon(LowLevelPhysics2D.SegmentGeometry geometryA,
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

Check the intersection between Segment and Polygon geometries.
