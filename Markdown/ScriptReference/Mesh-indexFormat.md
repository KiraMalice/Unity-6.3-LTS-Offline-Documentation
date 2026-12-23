---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh-indexFormat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh-indexFormat.html"
source_sha256: 67d890130ef11dcfe6d521ac8f712aaf198f159f5077be59638560d5e5a489b3
---

# [Mesh](Mesh.md).indexFormat

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public Rendering.IndexFormat indexFormat;
```

### Description

Format of the mesh index buffer data.

Index buffer can either be 16 bit (supports up to 65535 vertices in a mesh), or 32 bit (supports up to 4 billion vertices).
Default index format is 16 bit, since that takes less memory and bandwidth.  
  
Note that GPU support for 32 bit indices is not guaranteed on all platforms; for example Android devices
with Mali-400 GPU do not support them. When using 32 bit indices on such a platform, a warning message will be
logged and mesh will not render.  
  
**Note:** the maximum possible vertex index (for example, 0xFFFF for a 16 bit index format) might not be usable. Some graphics APIs and GPUs skip rendering triangles with maximum vertex indices.  
  
Changing `indexFormat` sets [subMeshCount](Mesh-subMeshCount.md) to one and clears the index buffer.  
  
Refer to [Mesh.MeshData.GetIndexData](Mesh.MeshData.GetIndexData.md) for an example.  
  
Additional resources: [IndexFormat](Rendering.IndexFormat.md), [ModelImporter.indexFormat](ModelImporter-indexFormat.md), [SetIndices](Mesh.SetIndices.md), [SetTriangles](Mesh.SetTriangles.md), [SetIndexBufferParams](Mesh.SetIndexBufferParams.md), [SetIndexBufferData](Mesh.SetIndexBufferData.md), [MeshData](Mesh.MeshData.md).
