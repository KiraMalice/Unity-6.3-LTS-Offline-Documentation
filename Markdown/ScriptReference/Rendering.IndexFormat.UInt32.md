---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.IndexFormat.UInt32.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.IndexFormat.UInt32.html"
source_sha256: 65f9a4e8967e5c5a0bac3dbeec71640980da6f772efd0b6f202166234cdccfd9
---

# [IndexFormat](Rendering.IndexFormat.md).UInt32

## Declaration

```csharp

```

### Description

32 bit mesh index buffer format.

This format supports meshes with up to 4 billion vertices.  
  
Note that GPU support for 32 bit indices is not guaranteed on all platforms; for example Android devices
with Mali-400 GPU do not support them. When using 32 bit indices on such a platform, a warning message will be
logged and mesh will not render.  
  
Additional resources: [Mesh.indexFormat](Mesh-indexFormat.md), [ModelImporter.indexFormat](ModelImporter-indexFormat.md), [SystemInfo.supports32bitsIndexBuffer](SystemInfo-supports32bitsIndexBuffer.md).
