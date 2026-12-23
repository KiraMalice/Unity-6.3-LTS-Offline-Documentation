---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShape-polygonGeometry.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShape-polygonGeometry.html"
source_sha256: 598fad420681997f3e7d04062e173088522a000213970aba0b09d18fd06fdd62
---

# [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md).polygonGeometry

## Declaration

```csharp
public LowLevelPhysics2D.PolygonGeometry polygonGeometry;
```

### Description

Get/Set the Polygon associated with this shape.
When getting the shape geometry, the shape type must match the geometry type otherwise an warning will be produced and an invalid geometry will be returned.
Setting the geometry will change the type of shape represented even if the shape type was different before.
Setting the geometry will also result in waking the body the shape is attached to.
