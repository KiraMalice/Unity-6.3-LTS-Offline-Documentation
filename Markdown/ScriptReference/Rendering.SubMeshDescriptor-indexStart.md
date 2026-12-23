---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.SubMeshDescriptor-indexStart.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.SubMeshDescriptor-indexStart.html"
source_sha256: 26a3155a204096f7dddc75e6511411d607b5e6cdee1d171e2801b175d72efd32
---

# [SubMeshDescriptor](Rendering.SubMeshDescriptor.md).indexStart

## Declaration

```csharp
public int indexStart;
```

### Description

Starting point inside the whole Mesh index buffer where the face index data is found.

This property, together with [indexCount](Rendering.SubMeshDescriptor-indexCount.md), determines which part of the whole index buffer is used by
a particular sub-mesh. Values in the index buffer are interpreted according to the [topology](Rendering.SubMeshDescriptor-topology.md) property,
for example the usual [MeshTopology.Triangles](MeshTopology.Triangles.md) topology needs three indices for each triangle.  
  
Additional resources: [indexCount](Rendering.SubMeshDescriptor-indexCount.md), [Mesh.SetSubMesh](Mesh.SetSubMesh.md), [Mesh.GetSubMesh](Mesh.GetSubMesh.md), [Mesh.SetIndexBufferParams](Mesh.SetIndexBufferParams.md), [Mesh.SetIndexBufferData](Mesh.SetIndexBufferData.md).
