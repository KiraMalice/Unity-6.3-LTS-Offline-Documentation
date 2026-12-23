---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.MeshData.SetIndexBufferParams.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.MeshData.SetIndexBufferParams.html"
source_sha256: d6e3c6158e25a2ccc7d5f563c18b601959d328c6925021a7f31a8c592a182de1
---

# [Mesh.MeshData](Mesh.MeshData.md).SetIndexBufferParams

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public void SetIndexBufferParams(int indexCount,
Rendering.IndexFormat format);
```

### Parameters

| Parameter | Description |
| --- | --- |
| indexCount | The size of the index buffer. |
| format | The format of the indices. |

### Description

Sets the index buffer size and format of the Mesh that Unity creates from the `MeshData`.

Use this method to set the index buffer size and format for the Mesh that Unity creates from the `MeshData` struct. For details, see [Mesh.SetIndexBufferParams](Mesh.SetIndexBufferParams.md).  
  
After you have set the index buffer parameters, you can write the indices into the array returned by [Mesh.MeshData.GetIndexData](Mesh.MeshData.GetIndexData.md). If you call this method on a read-only `MeshData`, Unity throws an exception.  
  
Additional resources: [Mesh.AllocateWritableMeshData](Mesh.AllocateWritableMeshData.md), [Mesh.AcquireReadOnlyMeshData](Mesh.AcquireReadOnlyMeshData.md).
