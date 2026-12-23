---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.ChainSegmentGeometry.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.ChainSegmentGeometry.html"
source_sha256: 875a0e54a3484a04fc15a98f9d94a0b9f99fdd99daf7b8bee93ce12054626060
---

# ChainSegmentGeometry

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

The geometry of a chain line segment with one-sided collision which only collides on the "right" side.
Several of these are generated for a chain, connected as ghost1 -> point1 -> point2 -> ghost2.

### Static Properties

| Property | Description |
| --- | --- |
| [defaultGeometry](LowLevelPhysics2D.ChainSegmentGeometry-defaultGeometry.md) | Get the default Chain Segment. |

### Properties

| Property | Description |
| --- | --- |
| [ghost1](LowLevelPhysics2D.ChainSegmentGeometry-ghost1.md) | The tail ghost vertex. A ghost vertex is used by the solver to define how a collision response should be handled when a contact with the vertex occurs. |
| [ghost2](LowLevelPhysics2D.ChainSegmentGeometry-ghost2.md) | The head ghost vertex A ghost vertex is used by the solver to define how a collision response should be handled when a contact with the vertex occurs. |
| [isValid](LowLevelPhysics2D.ChainSegmentGeometry-isValid.md) | Check if the geometry is valid or not. |
| [segment](LowLevelPhysics2D.ChainSegmentGeometry-segment.md) | The Segment. |

### Constructors

| Constructor | Description |
| --- | --- |
| [ChainSegmentGeometry](LowLevelPhysics2D.ChainSegmentGeometry-ctor.md) | Create a default ChainSegment. See ChainSegmentGeometry.defaultGeometry. |

### Public Methods

| Method | Description |
| --- | --- |
| [CalculateAABB](LowLevelPhysics2D.ChainSegmentGeometry.CalculateAABB.md) | Calculate the AABB of the geometry. |
| [CastRay](LowLevelPhysics2D.ChainSegmentGeometry.CastRay.md) | Calculate if a world ray intersects the geometry. See CastResult. |
| [CastShape](LowLevelPhysics2D.ChainSegmentGeometry.CastShape.md) | Calculate if a cast shape intersects the geometry. Initially touching shapes are treated as a miss. You should check for overlap first if initial overlap is required. See CastShapeInput and CastResult. |
| [ClosestPoint](LowLevelPhysics2D.ChainSegmentGeometry.ClosestPoint.md) | Calculate the closest point on this geometry to the specified point. |
| [InverseTransform](LowLevelPhysics2D.ChainSegmentGeometry.InverseTransform.md) | Inverse-Transform the geometry. |
| [Transform](LowLevelPhysics2D.ChainSegmentGeometry.Transform.md) | Transform the geometry. |
