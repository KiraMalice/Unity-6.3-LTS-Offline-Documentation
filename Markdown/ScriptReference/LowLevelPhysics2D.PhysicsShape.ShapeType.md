---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShape.ShapeType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShape.ShapeType.html"
source_sha256: 86b5acf1dfe0419e58acbd0db9a2663b5635d4f4d087ac05a1469882f08c3dc6
---

# ShapeType

enumeration

## Declaration

```csharp

```

### Description

The type of shape.
Some shapes are "closed" meaning they have an interior which will produce contacts.
Some shapes are "open" meaning they do not have an interior and will only produce contacts when their boundary is intersected.

### Properties

| Property | Description |
| --- | --- |
| [Circle](LowLevelPhysics2D.PhysicsShape.ShapeType.Circle.md) | A circle with an offset. This is a closed shape. See CircleGeometry. |
| [Capsule](LowLevelPhysics2D.PhysicsShape.ShapeType.Capsule.md) | A capsule is an extruded circle. This is a closed shape. See CapsuleGeometry. |
| [Segment](LowLevelPhysics2D.PhysicsShape.ShapeType.Segment.md) | A line segment. This is an open shape. See SegmentGeometry. |
| [Polygon](LowLevelPhysics2D.PhysicsShape.ShapeType.Polygon.md) | A convex polygon. This is a closed shape. See PolygonGeometry. |
| [ChainSegment](LowLevelPhysics2D.PhysicsShape.ShapeType.ChainSegment.md) | A Chain of line segments that are joined together with other line segments. This is an open shape. This is indirectly created and owned by a chain. See ChainSegmentGeometry and ChainGeometry. |
