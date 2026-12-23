---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.SegmentGeometry.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.SegmentGeometry.html"
source_sha256: 2356c42dd306e4983e1e991962d4085ae0e538d9475bf6d9254ba18439390b14
---

# SegmentGeometry

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

The geometry of a line segment.
See [PhysicsBody.CreateShape](LowLevelPhysics2D.PhysicsBody.CreateShape.md).

### Static Properties

| Property | Description |
| --- | --- |
| [defaultGeometry](LowLevelPhysics2D.SegmentGeometry-defaultGeometry.md) | Get the default Segment. The line segment is directed towards the left. |

### Properties

| Property | Description |
| --- | --- |
| [backward](LowLevelPhysics2D.SegmentGeometry-backward.md) | Calculate the vector from SegmentGeometry.point2 to SegmentGeometry.point1. See SegmentGeometry.forward. |
| [forward](LowLevelPhysics2D.SegmentGeometry-forward.md) | Calculate the vector from SegmentGeometry.point1 to SegmentGeometry.point2. See SegmentGeometry.backward. |
| [isValid](LowLevelPhysics2D.SegmentGeometry-isValid.md) | Check if the geometry is valid or not. |
| [midPoint](LowLevelPhysics2D.SegmentGeometry-midPoint.md) | The mid-point between SegmentGeometry.point1 and SegmentGeometry.point2. |
| [point1](LowLevelPhysics2D.SegmentGeometry-point1.md) | The first point. |
| [point2](LowLevelPhysics2D.SegmentGeometry-point2.md) | The second point. |

### Constructors

| Constructor | Description |
| --- | --- |
| [SegmentGeometry](LowLevelPhysics2D.SegmentGeometry-ctor.md) | Create a default Segment. See SegmentGeometry.defaultGeometry. |

### Public Methods

| Method | Description |
| --- | --- |
| [CalculateAABB](LowLevelPhysics2D.SegmentGeometry.CalculateAABB.md) | Calculate the AABB of the geometry. |
| [CastRay](LowLevelPhysics2D.SegmentGeometry.CastRay.md) | Calculate if a world ray intersects the geometry. See CastResult. |
| [CastShape](LowLevelPhysics2D.SegmentGeometry.CastShape.md) | Calculate if a cast shape intersects the geometry. Initially touching shapes are treated as a miss. You should check for overlap first if initial overlap is required. See CastShapeInput and CastResult. |
| [ClosestPoint](LowLevelPhysics2D.SegmentGeometry.ClosestPoint.md) | Calculate the closest point on this geometry to the specified point. |
| [Intersect](LowLevelPhysics2D.SegmentGeometry.Intersect.md) | Check the intersection between this geometry and another. |
| [InverseTransform](LowLevelPhysics2D.SegmentGeometry.InverseTransform.md) | Inverse-Transform the geometry. |
| [Scale](LowLevelPhysics2D.SegmentGeometry.Scale.md) | Scale the geometry along the SegmentGeometry.forward and SegmentGeometry.backward direction. |
| [Transform](LowLevelPhysics2D.SegmentGeometry.Transform.md) | Transform the geometry. |

### Static Methods

| Method | Description |
| --- | --- |
| [Create](LowLevelPhysics2D.SegmentGeometry.Create.md) | Create a Segment. |
