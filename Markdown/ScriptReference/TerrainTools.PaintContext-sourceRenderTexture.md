---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.PaintContext-sourceRenderTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.PaintContext-sourceRenderTexture.html"
source_sha256: 9afc1d5c1be9c45bedfbdcdc1da607cab2765c0888726e37ae997cdd9ef53425
---

# [PaintContext](TerrainTools.PaintContext.md).sourceRenderTexture

## Declaration

```csharp
public RenderTexture sourceRenderTexture;
```

### Description

(Read Only) Render target that stores the original data from the Terrain tiles.

This RenderTexture contains all of the data collected from all Terrain tiles that intersect the PaintContext.
The RenderTexture is created by [PaintContext.CreateRenderTargets](TerrainTools.PaintContext.CreateRenderTargets.md), and populated by one of the Gather functions ([PaintContext.GatherHeightmap](TerrainTools.PaintContext.GatherHeightmap.md), [PaintContext.GatherAlphamap](TerrainTools.PaintContext.GatherAlphamap.md) or [PaintContext.GatherNormals](TerrainTools.PaintContext.GatherNormals.md)).  
  
 Additional resources: [PaintContext](TerrainTools.PaintContext.md), [PaintContext.destinationRenderTexture](TerrainTools.PaintContext-destinationRenderTexture.md).
