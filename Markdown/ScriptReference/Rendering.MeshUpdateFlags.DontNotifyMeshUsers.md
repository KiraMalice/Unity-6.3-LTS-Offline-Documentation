---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.MeshUpdateFlags.DontNotifyMeshUsers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.MeshUpdateFlags.DontNotifyMeshUsers.html"
source_sha256: 5b17a4bb900ab8561e94e939c05b24cff49b07bb9482026a672dda82475e2f8b
---

# [MeshUpdateFlags](Rendering.MeshUpdateFlags.md).DontNotifyMeshUsers

## Declaration

```csharp

```

### Description

Indicates that Unity should not notify [Renderer](Renderer.md) components about a possible [Mesh](Mesh.md) bounds change, when you modify Mesh data.

When you modify Mesh data that could affect the geometry of the mesh, Unity's default behaviour is to notify all [Renderer](Renderer.md) components that use
this mesh, so that they can perform recalculations based on the new data that are typically desirable. For example, [MeshRenderer](MeshRenderer.md) components recalculate their bounding boxes, and the [ShapeModule](ParticleSystem.ShapeModule.md) rebuilds internal data used for mesh surface emission.  
  
If you supply the `MeshUpdateFlags.DontNotifyMeshUsers` flag when using the "advanced" Mesh API, Unity will omit these notifications. This can be beneficial to performance when you know that many mesh modifications will happen before the renderer components actually need to update.  
  
You must therefore make sure that you call [Mesh.MarkModified](Mesh.MarkModified.md) at a later point to notify the dependent renderer components that they should perform their recalculations.  
  
You can use this flag with the following "advanced" mesh API:
[Mesh.SetVertexBufferData](Mesh.SetVertexBufferData.md), [Mesh.SetIndexBufferData](Mesh.SetIndexBufferData.md) or [Mesh.SetSubMesh](Mesh.SetSubMesh.md)  
  
 For information about the difference between the simpler and more advanced methods of assigning data to a Mesh from script, see the notes on the [Mesh](Mesh.md) page.
