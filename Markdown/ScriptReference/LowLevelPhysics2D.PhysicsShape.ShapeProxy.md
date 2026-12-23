---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShape.ShapeProxy.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShape.ShapeProxy.html"
source_sha256: 63fefc6290a645039088850daf90ce016790560835090ae78e3a06ba1eba5625
---

# ShapeProxy

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

A proxy of a shape in a generic form suited to representing all support shape types.
You can provide between 1 and [PhysicsConstants.MaxPolygonVertices](LowLevelPhysics2D.PhysicsConstants.MaxPolygonVertices.md)and a radius.

- A [CircleGeometry](LowLevelPhysics2D.CircleGeometry.md) is a single point with a non-zero radius (zero radius is allowed however and defines a point).
- A [CapsuleGeometry](LowLevelPhysics2D.CapsuleGeometry.md) is two points with a non-zero radius.
- A [PolygonGeometry](LowLevelPhysics2D.PolygonGeometry.md) box is the points with and an optional radius.
- A [SegmentGeometry](LowLevelPhysics2D.SegmentGeometry.md) is two points with a zero radius.
- A [ChainSegmentGeometry](LowLevelPhysics2D.ChainSegmentGeometry.md) is two points with a zero radius.

To create a proxy, simply provide the geometry to the constructor.

### Properties

| Property | Description |
| --- | --- |
| [capsuleGeometry](LowLevelPhysics2D.PhysicsShape.ShapeProxy-capsuleGeometry.md) | Get a CapsuleGeometry from the shape proxy. The PhysicsShape.ShapeProxy.count must be 2. |
| [circleGeometry](LowLevelPhysics2D.PhysicsShape.ShapeProxy-circleGeometry.md) | Get a CircleGeometry from the shape proxy. The PhysicsShape.ShapeProxy.count must be 1. |
| [count](LowLevelPhysics2D.PhysicsShape.ShapeProxy-count.md) | The number of vertices. |
| [polygonGeometry](LowLevelPhysics2D.PhysicsShape.ShapeProxy-polygonGeometry.md) | Get a PolygonGeometry from the shape proxy. |
| [radius](LowLevelPhysics2D.PhysicsShape.ShapeProxy-radius.md) | The radius around the vertices. |
| [segmentGeometry](LowLevelPhysics2D.PhysicsShape.ShapeProxy-segmentGeometry.md) | Get a SegmentGeometry from the shape proxy. The PhysicsShape.ShapeProxy.count must be 2. |
| [vertices](LowLevelPhysics2D.PhysicsShape.ShapeProxy-vertices.md) | The shape vertices. |

### Constructors

| Constructor | Description |
| --- | --- |
| [PhysicsShape.ShapeProxy](LowLevelPhysics2D.PhysicsShape.ShapeProxy-ctor.md) | Create a shape proxy representing a single point. |
