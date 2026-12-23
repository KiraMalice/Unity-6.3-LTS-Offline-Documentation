---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.SubMeshDescriptor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.SubMeshDescriptor.html"
source_sha256: 4367b206ed8f7cd4dc870b1564ef142a193fbfa9c9348110096cb040f0ec77d0
---

# SubMeshDescriptor

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Contains information about a single sub-mesh of a [Mesh](Mesh.md).

Simple usage of [Mesh](Mesh.md) scripting API involves using functions like [Mesh.triangles](Mesh-triangles.md), [Mesh.vertices](Mesh-vertices.md) and so on.  
  
For advanced use cases that require maximum performance, you can use the advanced API, which has functions like [Mesh.SetSubMesh](Mesh.SetSubMesh.md), [Mesh.SetIndexBufferParams](Mesh.SetIndexBufferParams.md), and [Mesh.SetIndexBufferData](Mesh.SetIndexBufferData.md). This advanced API gives access to the underlying mesh data structures that primarily work on raw index buffers, vertex buffers and mesh subset data.  
  
A single sub-mesh represents part of the Mesh that is using one material. Many Meshes use just one material, but some
might use more. Information in a sub-mesh is composed of:

- [indexStart](Rendering.SubMeshDescriptor-indexStart.md) - starting point inside the whole Mesh index buffer where the face index data of this subset is found. See [Mesh.SetIndexBufferParams](Mesh.SetIndexBufferParams.md) and [Mesh.SetIndexBufferData](Mesh.SetIndexBufferData.md).
- [indexCount](Rendering.SubMeshDescriptor-indexCount.md) - index count for this sub-mesh. For example, in meshes with triangle topology, each triangle needs three indices.
- [topology](Rendering.SubMeshDescriptor-topology.md) - topology of this sub-mesh, most often [MeshTopology.Triangles](MeshTopology.Triangles.md).
- [baseVertex](Rendering.SubMeshDescriptor-baseVertex.md) - offset that is added to each value in the index buffer, to compute the final vertex index.
- [bounds](Rendering.SubMeshDescriptor-bounds.md) - bounding box of vertices in local space.
- [firstVertex](Rendering.SubMeshDescriptor-firstVertex.md) and [vertexCount](Rendering.SubMeshDescriptor-vertexCount.md) - range of vertices that are referenced by the index buffer of this sub-mesh.

The [bounds](Rendering.SubMeshDescriptor-bounds.md), [firstVertex](Rendering.SubMeshDescriptor-firstVertex.md) and [vertexCount](Rendering.SubMeshDescriptor-vertexCount.md) values are calculated automatically by [Mesh.SetSubMesh](Mesh.SetSubMesh.md), unless
[MeshUpdateFlags.DontRecalculateBounds](Rendering.MeshUpdateFlags.DontRecalculateBounds.md) flag is passed.  
  
Additional resources: [Mesh.SetSubMesh](Mesh.SetSubMesh.md), [Mesh.GetSubMesh](Mesh.GetSubMesh.md), [Mesh.SetIndexBufferParams](Mesh.SetIndexBufferParams.md), [Mesh.SetIndexBufferData](Mesh.SetIndexBufferData.md).

### Properties

| Property | Description |
| --- | --- |
| [baseVertex](Rendering.SubMeshDescriptor-baseVertex.md) | Offset that is added to each value in the index buffer, to compute the final vertex index. |
| [bounds](Rendering.SubMeshDescriptor-bounds.md) | Bounding box of vertices in local space. |
| [firstVertex](Rendering.SubMeshDescriptor-firstVertex.md) | First vertex in the index buffer for this sub-mesh. |
| [indexCount](Rendering.SubMeshDescriptor-indexCount.md) | Index count for this sub-mesh face data. |
| [indexStart](Rendering.SubMeshDescriptor-indexStart.md) | Starting point inside the whole Mesh index buffer where the face index data is found. |
| [topology](Rendering.SubMeshDescriptor-topology.md) | Face topology of this sub-mesh. |
| [vertexCount](Rendering.SubMeshDescriptor-vertexCount.md) | Number of vertices used by the index buffer of this sub-mesh. |

### Constructors

| Constructor | Description |
| --- | --- |
| [SubMeshDescriptor](Rendering.SubMeshDescriptor-ctor.md) | Create a submesh descriptor. |
