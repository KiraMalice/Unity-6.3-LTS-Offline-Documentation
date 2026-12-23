---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics2D.MaxPolygonShapeVertices.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics2D.MaxPolygonShapeVertices.html"
source_sha256: 7b9c2dee60bf09ae9f8f36d27d8a0687a32fbd344f0ffc9d32f5f6f86dc52091
---

# [Physics2D](Physics2D.md).MaxPolygonShapeVertices

## Declaration

```csharp
public static int MaxPolygonShapeVertices;
```

### Description

The maximum number of vertices allowed per primitive polygon shape type ([PhysicsShapeType2D.Polygon](PhysicsShapeType2D.Polygon.md)). (Read Only)

The low-level physics engine sets a maximum number of vertices allowed per convex polygon shape. This count is set to be a balance between flexibility and performance. Any time a polygon shape is encountered, all of its edges need to iterated to calculate collisions or perform queries. A value too large results in a lot of time discounting polygons. A value too small reduces the number of useful polygon shapes that can be created.  
  
**NOTE**: This is a compile-time constant that cannot be changed.
