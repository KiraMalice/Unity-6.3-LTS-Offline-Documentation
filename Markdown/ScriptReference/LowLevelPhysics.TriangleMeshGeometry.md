---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics.TriangleMeshGeometry.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics.TriangleMeshGeometry.html"
source_sha256: 7817c8b11799ec0b59f644034714b258fb543bdbdbf6a8ab65439375d222d4ca
---

# TriangleMeshGeometry

struct in
UnityEngine.LowLevelPhysics

/

Implemented in:[UnityEngine.PhysicsModule](UnityEngine.PhysicsModule.md)

  

Implements interfaces:[IGeometry](LowLevelPhysics.IGeometry.md)

## Declaration

```csharp

```

### Description

Contains the basic geometric shape of a non-convex mesh (sometimes known as a triangle mesh).

The only way to retrieve this shape is to use the MeshCollider.Geometry property to get it from a non-convex [MeshCollider](MeshCollider.md) component.

### Properties

| Property | Description |
| --- | --- |
| [GeometryType](LowLevelPhysics.TriangleMeshGeometry.GeometryType.md) | Returns the geometry type of this shape, which is TriangleMeshGeometry. |
| [Scale](LowLevelPhysics.TriangleMeshGeometry.Scale.md) | The scale of this geometry. |
| [ScaleAxisRotation](LowLevelPhysics.TriangleMeshGeometry.ScaleAxisRotation.md) | The rotation of the scale axis of this geometry. |
