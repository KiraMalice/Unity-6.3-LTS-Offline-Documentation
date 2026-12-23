---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics.ConvexMeshGeometry.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics.ConvexMeshGeometry.html"
source_sha256: 6b5102820d02413f24a5b5b5f38b0529f8117dc35da0c17e1bfed2263e5afc66
---

# ConvexMeshGeometry

struct in
UnityEngine.LowLevelPhysics

/

Implemented in:[UnityEngine.PhysicsModule](UnityEngine.PhysicsModule.md)

  

Implements interfaces:[IGeometry](LowLevelPhysics.IGeometry.md)

## Declaration

```csharp

```

### Description

Contains the basic geometric shape of a convex mesh.

The only way to retrieve this shape is to use the MeshCollider.Geometry property to get it from a convex [MeshCollider](MeshCollider.md) component.

### Properties

| Property | Description |
| --- | --- |
| [GeometryType](LowLevelPhysics.ConvexMeshGeometry.GeometryType.md) | Returns the geometry type of this shape, which is ConvexMeshGeometry. |
| [Scale](LowLevelPhysics.ConvexMeshGeometry.Scale.md) | The scale of this geometry. |
| [ScaleAxisRotation](LowLevelPhysics.ConvexMeshGeometry.ScaleAxisRotation.md) | The rotation of the scale axis of this geometry. |
