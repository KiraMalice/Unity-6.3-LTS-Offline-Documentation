---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.CapsuleGeometry.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.CapsuleGeometry.html"
source_sha256: 59e571af5f71d262e4e12237112108180f6ead92f6a8748da60d45b19d341043
---

# CapsuleGeometry

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

The geometry of a closed capsule which can be viewed as two semi-circles connected by a rectangle.
See [PhysicsBody.CreateShape](LowLevelPhysics2D.PhysicsBody.CreateShape.md).

### Static Properties

| Property | Description |
| --- | --- |
| [defaultGeometry](LowLevelPhysics2D.CapsuleGeometry-defaultGeometry.md) | Get the default Capsule. |

### Properties

| Property | Description |
| --- | --- |
| [center1](LowLevelPhysics2D.CapsuleGeometry-center1.md) | Local center of the first semi-circle. |
| [center2](LowLevelPhysics2D.CapsuleGeometry-center2.md) | Local center of the second semi-circle. |
| [isValid](LowLevelPhysics2D.CapsuleGeometry-isValid.md) | Check if the geometry is valid or not. |
| [radius](LowLevelPhysics2D.CapsuleGeometry-radius.md) | The radius of the semi-circles. |

### Constructors

| Constructor | Description |
| --- | --- |
| [CapsuleGeometry](LowLevelPhysics2D.CapsuleGeometry-ctor.md) | Create a default Capsule. See CapsuleGeometry.defaultGeometry. |

### Public Methods

| Method | Description |
| --- | --- |
| [CalculateAABB](LowLevelPhysics2D.CapsuleGeometry.CalculateAABB.md) | Calculate the AABB of the geometry. |
| [CalculateMassConfiguration](LowLevelPhysics2D.CapsuleGeometry.CalculateMassConfiguration.md) | Calculate the mass configuration of the geometry. |
| [CastRay](LowLevelPhysics2D.CapsuleGeometry.CastRay.md) | Calculate if a world ray intersects the geometry. See CastResult. |
| [CastShape](LowLevelPhysics2D.CapsuleGeometry.CastShape.md) | Calculate if a cast shape intersects the geometry. Initially touching shapes are treated as a miss. You should check for overlap first if initial overlap is required. See CastShapeInput and CastResult. |
| [ClosestPoint](LowLevelPhysics2D.CapsuleGeometry.ClosestPoint.md) | Calculate the closest point on this geometry to the specified point. |
| [Intersect](LowLevelPhysics2D.CapsuleGeometry.Intersect.md) | Check the intersection between this geometry and another. |
| [InverseTransform](LowLevelPhysics2D.CapsuleGeometry.InverseTransform.md) | Inverse-Transform the geometry. |
| [OverlapPoint](LowLevelPhysics2D.CapsuleGeometry.OverlapPoint.md) | Calculate if a point overlaps the geometry. |
| [ToPolygons](LowLevelPhysics2D.CapsuleGeometry.ToPolygons.md) | Creates multiple PolygonGeometry from the geometry. A limit is imposed on small vertex distances so it is recommended that the geometry is scaled appropriately rather than on the returned geometry so geometry is not discarded due to it being invalid. |
| [Transform](LowLevelPhysics2D.CapsuleGeometry.Transform.md) | Transform the geometry. |
| [Validate](LowLevelPhysics2D.CapsuleGeometry.Validate.md) | Get a validated version of the geometry, if possible. |

### Static Methods

| Method | Description |
| --- | --- |
| [Create](LowLevelPhysics2D.CapsuleGeometry.Create.md) | Create a Capsule. |
