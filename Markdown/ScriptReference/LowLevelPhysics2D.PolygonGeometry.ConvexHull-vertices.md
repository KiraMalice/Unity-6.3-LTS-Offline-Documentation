---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PolygonGeometry.ConvexHull-vertices.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PolygonGeometry.ConvexHull-vertices.html"
source_sha256: 5e5a173340689ef094ff6a7aeaf1269f89f38d57f9b8b2e958c9afc1bb36be95
---

# [PolygonGeometry.ConvexHull](LowLevelPhysics2D.PolygonGeometry.ConvexHull.md).vertices

## Declaration

```csharp
public LowLevelPhysics2D.PhysicsShape.ShapeArray vertices;
```

### Description

The geometry vertices stored in a [ShapeArray](LowLevelPhysics2D.PhysicsShape.ShapeArray.md).

This is exposed directly as a field rather than a property as it is extremely unlikely to ever change and causes issues when changing values as a property.
