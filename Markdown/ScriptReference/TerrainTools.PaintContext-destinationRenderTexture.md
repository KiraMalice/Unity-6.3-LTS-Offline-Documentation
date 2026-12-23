---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.PaintContext-destinationRenderTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.PaintContext-destinationRenderTexture.html"
source_sha256: 1a83d1026b0cf08c8489b0ef6e5d736f6ea6d4abfb0423d2c62cf3fabe62fd66
---

# [PaintContext](TerrainTools.PaintContext.md).destinationRenderTexture

## Declaration

```csharp
public RenderTexture destinationRenderTexture;
```

### Description

(Read Only) RenderTexture that an edit operation writes to modify the data.

This RenderTexture stores the modified data represented by a PaintContext.
A terrain tool will typically read from `sourceRenderTexture`, modify the data, and write to `destinationRenderTexture`.
The Scatter functions ([PaintContext.ScatterHeightmap](TerrainTools.PaintContext.ScatterHeightmap.md) or [PaintContext.ScatterAlphamap](TerrainTools.PaintContext.ScatterAlphamap.md)) read from `destinationRenderTexture` to distribute the modified data back to the source Terrain tiles.
`destinationRenderTexture` is created by [PaintContext.CreateRenderTargets](TerrainTools.PaintContext.CreateRenderTargets.md), with size and format matching `sourceRenderTexture`.  
  
 Additional resources: [PaintContext](TerrainTools.PaintContext.md), [PaintContext.sourceRenderTexture](TerrainTools.PaintContext-sourceRenderTexture.md).
