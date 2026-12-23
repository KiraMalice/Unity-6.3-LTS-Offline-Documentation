---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsQuery.ChainSegmentAndPolygon.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsQuery.ChainSegmentAndPolygon.html"
source_sha256: 83a61c8c8951111c3dc05492ccf1f9b506a7ce4eca6f6df1c2d10aa4994c0096
---

# [PhysicsQuery](LowLevelPhysics2D.PhysicsQuery.md).ChainSegmentAndPolygon

## Declaration

```csharp
public static LowLevelPhysics2D.PhysicsShape.ContactManifold ChainSegmentAndPolygon(LowLevelPhysics2D.ChainSegmentGeometry geometryA,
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

Check the intersection between ChainSegment and Polygon geometries.
