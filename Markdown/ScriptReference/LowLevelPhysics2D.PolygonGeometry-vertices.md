---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PolygonGeometry-vertices.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PolygonGeometry-vertices.html"
source_sha256: ed1e7032a1c607ba08eaeb775fff512e7222205af62106eb0524c74e2f494417
---

# [PolygonGeometry](LowLevelPhysics2D.PolygonGeometry.md).vertices

## Declaration

```csharp
public LowLevelPhysics2D.PhysicsShape.ShapeArray vertices;
```

### Description

The geometry vertices stored in a [ShapeArray](LowLevelPhysics2D.PhysicsShape.ShapeArray.md).

This is exposed directly as a field rather than a property as it is extremely unlikely to ever change and causes issues when changing values as a property.
