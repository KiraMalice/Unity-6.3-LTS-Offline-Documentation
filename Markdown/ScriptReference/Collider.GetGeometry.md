---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider.GetGeometry.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider.GetGeometry.html"
source_sha256: 003e416984dd14d7ed7b401feeb20daa03417710b50b7efe1aaca9154458b4ff
---

# [Collider](Collider.md).GetGeometry

## Declaration

```csharp
public T GetGeometry();
```

### Returns

**T**
Type of geometrical shape.

### Description

Returns the geometric shape of the collider of the requested type.

Throws an InvalidOperationException if you request a shape that is not present in the collider.
Additional resources: [BoxGeometry](LowLevelPhysics.BoxGeometry.md), [SphereGeometry](LowLevelPhysics.SphereGeometry.md), [CapsuleGeometry](LowLevelPhysics2D.CapsuleGeometry.md), [ConvexMeshGeometry](LowLevelPhysics.ConvexMeshGeometry.md), [TriangleMeshGeometry](LowLevelPhysics.TriangleMeshGeometry.md), [TerrainGeometry](LowLevelPhysics.TerrainGeometry.md).
