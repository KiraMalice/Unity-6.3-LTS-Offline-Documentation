---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.CircleGeometry.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.CircleGeometry.html"
source_sha256: cf1bf327bd6b1a0fd25fb8f88399db412b2f697d40d2a939f32ab087630935c0
---

# CircleGeometry

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

The geometry of a closed circle.
See [PhysicsBody.CreateShape](LowLevelPhysics2D.PhysicsBody.CreateShape.md).

### Static Properties

| Property | Description |
| --- | --- |
| [defaultGeometry](LowLevelPhysics2D.CircleGeometry-defaultGeometry.md) | Get the default Circle. |

### Properties

| Property | Description |
| --- | --- |
| [center](LowLevelPhysics2D.CircleGeometry-center.md) | The local center. |
| [isValid](LowLevelPhysics2D.CircleGeometry-isValid.md) | Check if the geometry is valid or not. |
| [radius](LowLevelPhysics2D.CircleGeometry-radius.md) | The radius. |

### Constructors

| Constructor | Description |
| --- | --- |
| [CircleGeometry](LowLevelPhysics2D.CircleGeometry-ctor.md) | Create a default Circle. See CircleGeometry.defaultGeometry. |

### Public Methods

| Method | Description |
| --- | --- |
| [CalculateAABB](LowLevelPhysics2D.CircleGeometry.CalculateAABB.md) | Calculate the AABB of the geometry. |
| [CalculateMassConfiguration](LowLevelPhysics2D.CircleGeometry.CalculateMassConfiguration.md) | Calculate the mass configuration of the geometry. |
| [CastRay](LowLevelPhysics2D.CircleGeometry.CastRay.md) | Calculate if a world ray intersects the geometry. See CastResult. |
| [CastShape](LowLevelPhysics2D.CircleGeometry.CastShape.md) | Calculate if a cast shape intersects the geometry. Initially touching shapes are treated as a miss. You should check for overlap first if initial overlap is required. See CastShapeInput and CastResult. |
| [ClosestPoint](LowLevelPhysics2D.CircleGeometry.ClosestPoint.md) | Calculate the closest point on this geometry to the specified point. |
| [Intersect](LowLevelPhysics2D.CircleGeometry.Intersect.md) | Check the intersection between this geometry and another. |
| [InverseTransform](LowLevelPhysics2D.CircleGeometry.InverseTransform.md) | Inverse-Transform the geometry. |
| [OverlapPoint](LowLevelPhysics2D.CircleGeometry.OverlapPoint.md) | Calculate if a point overlaps the geometry. |
| [ToPolygons](LowLevelPhysics2D.CircleGeometry.ToPolygons.md) | Creates multiple PolygonGeometry from the geometry. A limit is imposed on small vertex distances so it is recommended that the geometry is scaled appropriately rather than on the returned geometry so geometry is not discarded due to it being invalid. |
| [Transform](LowLevelPhysics2D.CircleGeometry.Transform.md) | Transform the geometry. |

### Static Methods

| Method | Description |
| --- | --- |
| [Create](LowLevelPhysics2D.CircleGeometry.Create.md) | Create Circle. |
