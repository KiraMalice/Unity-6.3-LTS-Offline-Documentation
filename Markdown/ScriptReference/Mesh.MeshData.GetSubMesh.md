---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.MeshData.GetSubMesh.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.MeshData.GetSubMesh.html"
source_sha256: c0d3f9ff655e3bc824c699d043528d0b34a18ef3ee9704516774e4aa88bd3fea
---

# [Mesh.MeshData](Mesh.MeshData.md).GetSubMesh

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public Rendering.SubMeshDescriptor GetSubMesh(int index);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The index of the sub-mesh. See [subMeshCount](Mesh.MeshData-subMeshCount.md). If you specify an out of range index, Unity throws an exception. |

### Returns

**SubMeshDescriptor**
Returns sub-mesh data.

### Description

Gets data about a given sub-mesh in the `MeshData`.

Additional resources: [Mesh.GetSubMesh](Mesh.GetSubMesh.md), [subMeshCount](Mesh.MeshData-subMeshCount.md), [SubMeshDescriptor](Rendering.SubMeshDescriptor.md), [Mesh.AcquireReadOnlyMeshData](Mesh.AcquireReadOnlyMeshData.md).
