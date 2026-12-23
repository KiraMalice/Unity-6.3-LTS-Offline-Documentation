---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MeshRenderer-enlightenVertexStream.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MeshRenderer-enlightenVertexStream.html"
source_sha256: 065298f2b90a7af6c8da931bbd6dc77cf0a2884c0511dd08f4199a45a306f53b
---

# [MeshRenderer](MeshRenderer.md).enlightenVertexStream

[Switch to Manual](../Manual/class-MeshRenderer.md "Go to MeshRenderer Component in the Manual")

## Declaration

```csharp
public Mesh enlightenVertexStream;
```

### Description

Vertex attributes that override the primary mesh when the MeshRenderer uses lightmaps in the Realtime Global Illumination system.

This vertex stream is used exclusively for UVs for real-time lightmaps.  
  
When Unity renders a `MeshRenderer` that uses real-time lightmaps, Unity streams the data in `MeshRenderer.enlightenVertexStream` to `TEXCOORD2` instead of the data in [Mesh.uv3](Mesh-uv3.md)]. For more information, see [Lightmap UVs](../Manual/LightingGiUvs.md).  
  
This data is not serialized. Unity calculates the UVs for the Realtime Global Illumination system during the precompute stage.
