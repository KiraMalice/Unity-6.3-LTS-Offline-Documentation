---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.IndexFormat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.IndexFormat.html"
source_sha256: eb22304a695ef07ec1eccd80fb71f5596d6df80cd63a0c33422fd71d131f3bc0
---

# IndexFormat

enumeration

## Declaration

```csharp

```

### Description

Format of the mesh index buffer data.

Index buffer can either be 16 bit (supports up to 65535 vertices in a mesh), or 32 bit (supports up to 4 billion vertices).
Default index format is 16 bit, since that takes less memory and bandwidth.  
  
Note that GPU support for 32 bit indices is not guaranteed on all platforms; for example Android devices
with Mali-400 GPU do not support them. When using 32 bit indices on such a platform, a warning message will be
logged and mesh will not render.  
  
**Note:** the maximum possible vertex index (for example, 0xFFFF for a 16 bit index format) might not be usable. Some graphics APIs and GPUs skip rendering triangles with maximum vertex indices.  
  
Additional resources: [Mesh.indexFormat](Mesh-indexFormat.md), [ModelImporter.indexFormat](ModelImporter-indexFormat.md), [Mesh.SetIndices](Mesh.SetIndices.md).

### Properties

| Property | Description |
| --- | --- |
| [UInt16](Rendering.IndexFormat.UInt16.md) | 16 bit mesh index buffer format. |
| [UInt32](Rendering.IndexFormat.UInt32.md) | 32 bit mesh index buffer format. |
