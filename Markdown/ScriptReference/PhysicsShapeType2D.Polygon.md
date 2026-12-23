---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsShapeType2D.Polygon.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsShapeType2D.Polygon.html"
source_sha256: df5e3006a179ab204ab74534bd5cfb36fa29f6a16eabe41b5a13d302e93c92e8
---

# [PhysicsShapeType2D](PhysicsShapeType2D.md).Polygon

## Declaration

```csharp

```

### Description

Use a convex polygon shape to interpret the [PhysicsShape2D](PhysicsShape2D.md) geometry.

A polygon geometry type is comprised of a minimum of three (triangle) vertices and maximum defined by [Physics2D.MaxPolygonShapeVertices](Physics2D.MaxPolygonShapeVertices.md) in the [PhysicsShape2D](PhysicsShape2D.md). The vertices represent a set of consecutive edges where each vertex connects to the next vertex with the last vertex automatically representing an edge connecting to the first vertex resulting in a closed primitive shape. These edges must result in a convex polygon. If this is not the case then the physics system will constrain the polygon to be convex by producing a convex hull. All polygon collision detection uses convex polygons for performance reasons.
