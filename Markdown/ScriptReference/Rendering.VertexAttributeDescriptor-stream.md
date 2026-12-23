---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.VertexAttributeDescriptor-stream.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.VertexAttributeDescriptor-stream.html"
source_sha256: 256f6723a58970ff8b8e8451450eefdfab88e17c706b8d09ffef072d4cc71ea4
---

# [VertexAttributeDescriptor](Rendering.VertexAttributeDescriptor.md).stream

## Declaration

```csharp
public int stream;
```

### Description

Which vertex buffer stream the attribute should be in.

Unity supports up to 4 vertex streams, most meshes use one stream for all attributes. Default value is 0.  
  
For a mesh to be compatible with a [SkinnedMeshRenderer](SkinnedMeshRenderer.md), it must have multiple vertex streams: one for deformed data (positions, normals, tangents), one for static data (colors and texture coordinates), and one for skinning data (blend weights and blend indices).  
  
Additional resources: [Mesh.SetVertexBufferParams](Mesh.SetVertexBufferParams.md).
