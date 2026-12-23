---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.MarkModified.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.MarkModified.html"
source_sha256: 7645924146f485bfeb14cbe5be2ad2c28c1db53f5653307dd1ca2d3bda45c975
---

# [Mesh](Mesh.md).MarkModified

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public void MarkModified();
```

### Description

Notify [Renderer](Renderer.md) components of mesh geometry change.

By default, whenever Mesh data changes that could affect the geometry of the mesh, all [Renderer](Renderer.md) components that use
this mesh get notified. For example, [MeshRenderer](MeshRenderer.md) components recalculate their bounding boxes, and [ShapeModule](ParticleSystem.ShapeModule.md)
rebuild internal data used for mesh surface emission.  
  
However a [MeshUpdateFlags.DontNotifyMeshUsers](Rendering.MeshUpdateFlags.DontNotifyMeshUsers.md) flag can be used in [Mesh.SetVertexBufferData](Mesh.SetVertexBufferData.md),
[Mesh.SetIndexBufferData](Mesh.SetIndexBufferData.md) or [Mesh.SetSubMesh](Mesh.SetSubMesh.md) in order to skip this notification.
This can be beneficial when you know that many mesh modifications will happen before the
renderer components will need to actually update. A manual call to `MarkModified` can be used later
to notify the dependent renderer components of a mesh geometry change.  
  
`MarkModified` function only needs to be called if you actually use the `DontNotifyMeshUsers` flag. In all other cases
the mesh change notifications happen automatically.  
  
Additional resources: [Mesh.SetVertexBufferData](Mesh.SetVertexBufferData.md), [Mesh.SetIndexBufferData](Mesh.SetIndexBufferData.md), [Mesh.SetSubMesh](Mesh.SetSubMesh.md).
