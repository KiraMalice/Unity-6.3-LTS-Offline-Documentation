---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.SubMeshDescriptor-indexCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.SubMeshDescriptor-indexCount.html"
source_sha256: 05586dfa927970c4c64e50d4af26b0c23637c89bc8a7bc5b7daf6fb4afc9c346
---

# [SubMeshDescriptor](Rendering.SubMeshDescriptor.md).indexCount

## Declaration

```csharp
public int indexCount;
```

### Description

Index count for this sub-mesh face data.

This property, together with [indexStart](Rendering.SubMeshDescriptor-indexStart.md), determines which part of the whole index buffer is used by
a particular sub-mesh. Values in the index buffer are interpreted according to the [topology](Rendering.SubMeshDescriptor-topology.md) property,
for example the usual [MeshTopology.Triangles](MeshTopology.Triangles.md) topology needs three indices for each triangle.  
  
Additional resources: [indexStart](Rendering.SubMeshDescriptor-indexStart.md), [Mesh.SetSubMesh](Mesh.SetSubMesh.md), [Mesh.GetSubMesh](Mesh.GetSubMesh.md), [Mesh.SetIndexBufferParams](Mesh.SetIndexBufferParams.md), [Mesh.SetIndexBufferData](Mesh.SetIndexBufferData.md).
