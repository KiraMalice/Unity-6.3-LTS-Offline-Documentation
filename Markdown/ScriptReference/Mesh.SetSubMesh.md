---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.SetSubMesh.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.SetSubMesh.html"
source_sha256: b5200c817dbf688d9a60cfbf85d13d0ad7a75f9b4a5eac9761a2c8ef8b280636
---

# [Mesh](Mesh.md).SetSubMesh

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public void SetSubMesh(int index,
Rendering.SubMeshDescriptor desc,
Rendering.MeshUpdateFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | Sub-mesh index. See [subMeshCount](Mesh-subMeshCount.md). Out of range indices throw an exception. |
| desc | Sub-mesh data. |
| flags | Flags controlling the function behavior, see [MeshUpdateFlags](Rendering.MeshUpdateFlags.md). |

### Description

Sets the information about a sub-mesh of the Mesh.

Note that `SetSubMesh`, [SubMeshDescriptor](Rendering.SubMeshDescriptor.md), and [SetIndexBufferData](Mesh.SetIndexBufferData.md) are designed for advanced users aiming for maximum performance, because they operate on the underlying mesh data structures that primarily work on raw index buffers, vertex buffers and mesh subset data. Using these methods, Unity performs very little data validation, so you must ensure your data is valid.  
  
 In particular, you must ensure that the SubMesh index range and topology are set to correct values. SubMesh indices, both indexStart and indexCount, must not overlap with any other SubMesh indices.  
  
 If using Mesh LODs, you must also ensure that the provided index range for each of the sub-meshes is large enough to contain all levels of detail used within that sub-mesh. You may be required to invoke [Mesh.SetLods](Mesh.SetLods.md) prior to setting the subMesh. You can disable validation by setting `flags` to [MeshUpdateFlags.DontValidateLodRanges](Rendering.MeshUpdateFlags.DontValidateLodRanges.md).  
  
 For information about the difference between the simpler and more advanced methods of assigning data to a Mesh from script, see the notes on the [Mesh](Mesh.md) page.  
  
 The [SubMeshDescriptor-bounds](Rendering.SubMeshDescriptor-bounds.md), [SubMeshDescriptor-firstVertex](Rendering.SubMeshDescriptor-firstVertex.md) and [SubMeshDescriptor-vertexCount](Rendering.SubMeshDescriptor-vertexCount.md) values of [SubMeshDescriptor](Rendering.SubMeshDescriptor.md)
are calculated automatically by `SetSubMesh`, unless [MeshUpdateFlags.DontRecalculateBounds](Rendering.MeshUpdateFlags.DontRecalculateBounds.md) flag is passed. Note that this only applies to the bounds of the SubMesh. You must call [Mesh.RecalculateBounds](Mesh.RecalculateBounds.md) to recalculate the bounds of the Mesh itself.  
  
 General usage pattern is:

```csharp
var mesh = new Mesh();

// setup vertex buffer data
mesh.vertices = ...;

// set index buffer
mesh.SetIndexBufferParams(...);
mesh.SetIndexBufferData(...);

// setup information about mesh subsets
mesh.subMeshCount = ...;
mesh.SetSubMesh(index, ...);

// update bounds of the mesh
mesh.RecalculateBounds();
```

For details on what data to set up for each sub-mesh, see [SubMeshDescriptor](Rendering.SubMeshDescriptor.md).  
  
Additional resources: [subMeshCount](Mesh-subMeshCount.md), [GetSubMesh](Mesh.GetSubMesh.md), [SetIndexBufferParams](Mesh.SetIndexBufferParams.md), [SetIndexBufferData](Mesh.SetIndexBufferData.md), [MeshUpdateFlags](Rendering.MeshUpdateFlags.md).
