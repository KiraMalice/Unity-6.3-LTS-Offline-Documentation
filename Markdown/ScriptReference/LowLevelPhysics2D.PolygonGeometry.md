---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PolygonGeometry.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PolygonGeometry.html"
source_sha256: 816a2db840d34ba33cafd08c1cde8f3ca87af3000e31c8d14419a5f89d929b58
---

# PolygonGeometry

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

The geometry of a closed convex polygon.  
  
 The geometry has a fixed maximum number of vertices as defined by the constant [PhysicsConstants.MaxPolygonVertices](LowLevelPhysics2D.PhysicsConstants.MaxPolygonVertices.md).
Polygon regions that require a larger quantity of vertices or are concave are defined by multiple polygon geometry using the [PhysicsComposer](LowLevelPhysics2D.PhysicsComposer.md) or the [PolygonGeometry.CreatePolygons](LowLevelPhysics2D.PolygonGeometry.CreatePolygons.md) utility.
See [PhysicsBody.CreateShape](LowLevelPhysics2D.PhysicsBody.CreateShape.md).

### Static Properties

| Property | Description |
| --- | --- |
| [defaultGeometry](LowLevelPhysics2D.PolygonGeometry-defaultGeometry.md) | Get the default Polygon. |

### Properties

| Property | Description |
| --- | --- |
| [centroid](LowLevelPhysics2D.PolygonGeometry-centroid.md) | The centroid of the polygon. |
| [count](LowLevelPhysics2D.PolygonGeometry-count.md) | The number of polygon vertices. |
| [isValid](LowLevelPhysics2D.PolygonGeometry-isValid.md) | Check if the geometry is valid or not. |
| [normals](LowLevelPhysics2D.PolygonGeometry-normals.md) | The geometry normal stored in a ShapeArray. |
| [radius](LowLevelPhysics2D.PolygonGeometry-radius.md) | The external radius for rounded polygons. |
| [vertices](LowLevelPhysics2D.PolygonGeometry-vertices.md) | The geometry vertices stored in a ShapeArray. |

### Constructors

| Constructor | Description |
| --- | --- |
| [PolygonGeometry](LowLevelPhysics2D.PolygonGeometry-ctor.md) | Create a default Polygon. See PolygonGeometry.defaultGeometry. |

### Public Methods

| Method | Description |
| --- | --- |
| [AsReadOnlySpan](LowLevelPhysics2D.PolygonGeometry.AsReadOnlySpan.md) | Get the polygon vertices as a read-only span. |
| [AsSpan](LowLevelPhysics2D.PolygonGeometry.AsSpan.md) | Get the polygon vertices as a span. |
| [CalculateAABB](LowLevelPhysics2D.PolygonGeometry.CalculateAABB.md) | Calculate the AABB of the geometry. |
| [CalculateMassConfiguration](LowLevelPhysics2D.PolygonGeometry.CalculateMassConfiguration.md) | Calculate the mass configuration of the geometry. |
| [CastRay](LowLevelPhysics2D.PolygonGeometry.CastRay.md) | Calculate if a world ray intersects the geometry. See CastResult. |
| [CastShape](LowLevelPhysics2D.PolygonGeometry.CastShape.md) | Calculate if a cast shape intersects the geometry. Initially touching shapes are treated as a miss. You should check for overlap first if initial overlap is required. See CastShapeInput and CastResult. |
| [ClosestPoint](LowLevelPhysics2D.PolygonGeometry.ClosestPoint.md) | Calculate the closest point on this geometry to the specified point. |
| [Intersect](LowLevelPhysics2D.PolygonGeometry.Intersect.md) | Check the intersection between this geometry and another. |
| [InverseTransform](LowLevelPhysics2D.PolygonGeometry.InverseTransform.md) | Inverse-Transform the geometry. |
| [OverlapPoint](LowLevelPhysics2D.PolygonGeometry.OverlapPoint.md) | Calculate if a point overlaps the geometry. |
| [Transform](LowLevelPhysics2D.PolygonGeometry.Transform.md) | Transform the specified geometry. |
| [Validate](LowLevelPhysics2D.PolygonGeometry.Validate.md) | Get a validated version of the geometry, if possible. |

### Static Methods

| Method | Description |
| --- | --- |
| [Create](LowLevelPhysics2D.PolygonGeometry.Create.md) | Create a Polygon from the specified vertices. The number of vertices must be in the range 3 to PhysicsConstants.MaxPolygonVertices. |
| [CreateBox](LowLevelPhysics2D.PolygonGeometry.CreateBox.md) | Create a Polygon as a four-sided box. |
| [CreatePolygons](LowLevelPhysics2D.PolygonGeometry.CreatePolygons.md) | Create multiple PolygonGeometry from a set of vertices. The vertices are assumed to produce a closed loop but can describe a concave shape if required. There must be at least 3 vertices. A limit is imposed on small vertex distances so be aware that this overload uses a vertex scale of Vector2.one so consider using the overload which allows you to increase this if required. |
| [DeleteVertex](LowLevelPhysics2D.PolygonGeometry.DeleteVertex.md) | Delete a vertex from the geometry returning a new geometry with updated normals and centroid. |
| [InsertVertex](LowLevelPhysics2D.PolygonGeometry.InsertVertex.md) | Insert a vertex into the geometry returning a new geometry with updated normals and centroid. |
