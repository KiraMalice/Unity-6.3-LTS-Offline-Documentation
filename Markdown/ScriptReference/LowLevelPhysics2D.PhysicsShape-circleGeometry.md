---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShape-circleGeometry.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShape-circleGeometry.html"
source_sha256: 4a1ee5ad351a4ac53cf0c3ed326b0e8816c85abc36472d418753153585fb9742
---

# [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md).circleGeometry

## Declaration

```csharp
public LowLevelPhysics2D.CircleGeometry circleGeometry;
```

### Description

Get/Set the Circle associated with this shape.
When getting the shape geometry, the shape type must match the geometry type otherwise an warning will be produced and an invalid geometry will be returned.
Setting the geometry will change the type of shape represented even if the shape type was different before.
Setting the geometry will result in waking the body the shape is attached to.
