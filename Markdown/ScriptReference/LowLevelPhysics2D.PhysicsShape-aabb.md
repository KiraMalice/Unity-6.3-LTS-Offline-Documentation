---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShape-aabb.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShape-aabb.html"
source_sha256: 88a011254c9292f94c41c3083c8b538b4d298ca9f07dba8ca45c41b979cce176
---

# [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md).aabb

## Declaration

```csharp
public LowLevelPhysics2D.PhysicsAABB aabb;
```

### Description

Get the world AABB that bounds this shape.
The bounds of the shape is inflated slightly due to speculative collision detection.
The inflation is smaller on Static shape types however it is not zero due to time-of-impact collision detection.
If an exact AABB is required then you can retrieve that via the shape geometry.
See [CircleGeometry.CalculateAABB](LowLevelPhysics2D.CircleGeometry.CalculateAABB.md), [CapsuleGeometry.CalculateAABB](LowLevelPhysics2D.CapsuleGeometry.CalculateAABB.md), [PolygonGeometry.CalculateAABB](LowLevelPhysics2D.PolygonGeometry.CalculateAABB.md) and [SegmentGeometry.CalculateAABB](LowLevelPhysics2D.SegmentGeometry.CalculateAABB.md).
