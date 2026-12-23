---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.IndexFormat.UInt16.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.IndexFormat.UInt16.html"
source_sha256: eacb2735f9b133c3f4811a11e9f6842246043c644fc6b7bc5b099b215e8aea15
---

# [IndexFormat](Rendering.IndexFormat.md).UInt16

## Declaration

```csharp

```

### Description

16 bit mesh index buffer format.

This format supports meshes with up to 65535 vertices.  
  
**Note:** the maximum possible vertex index (for example, 0xFFFF for a 16 bit index format) might not be usable. Some graphics APIs and GPUs skip rendering triangles with maximum vertex indices.  
  
Additional resources: [Mesh.indexFormat](Mesh-indexFormat.md), [ModelImporter.indexFormat](ModelImporter-indexFormat.md).
