---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MeshRenderer-additionalVertexStreams.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MeshRenderer-additionalVertexStreams.html"
source_sha256: ad0056cbbdb7f1d4ec95d685ce38ed15c8102cbef2e1d9e0fdb34cc162f77951
---

# [MeshRenderer](MeshRenderer.md).additionalVertexStreams

[Switch to Manual](../Manual/class-MeshRenderer.md "Go to MeshRenderer Component in the Manual")

## Declaration

```csharp
public Mesh additionalVertexStreams;
```

### Description

Vertex attributes in this mesh will override or add attributes of the primary mesh in the MeshRenderer.

This can be used for vertex painting tools, etc. This data is serialized.  
  
 For example, if the primary mesh doesn't contain the [Mesh.colors](Mesh-colors.md) channel, the colors from additionalVertexStreams are used. If the primary mesh contains the colors channel and the additionalVertexStreams mesh also has colors, then colors from additionalVertexStreams are used.  
  
 `MeshRenderer.additionalVertexStreams` isn't supported if you use either of the following:

- [Dynamic batching](../Manual/dynamic-batching.md)
- [GPU instancing](../Manual/GPUInstancing.md)
