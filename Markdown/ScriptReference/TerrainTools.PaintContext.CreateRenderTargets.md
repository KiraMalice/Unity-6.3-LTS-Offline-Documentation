---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.PaintContext.CreateRenderTargets.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.PaintContext.CreateRenderTargets.html"
source_sha256: 37d879afd27583dadeb0678d87508b2545edebb1dd0a96dac4974484daee97dc
---

# [PaintContext](TerrainTools.PaintContext.md).CreateRenderTargets

## Declaration

```csharp
public void CreateRenderTargets(RenderTextureFormat colorFormat);
```

### Parameters

| Parameter | Description |
| --- | --- |
| colorFormat | Render Texture format. |

### Description

Creates the `sourceRenderTexture` and `destinationRenderTexture`.

The render textures are created at a resolution matching the current [PaintContext.pixelRect](TerrainTools.PaintContext-pixelRect.md), using the specified [RenderTextureFormat](RenderTextureFormat.md).  
  
 This function is called internally by [TerrainPaintUtility.BeginPaintHeightmap](TerrainTools.TerrainPaintUtility.BeginPaintHeightmap.md), [TerrainPaintUtility.BeginPaintTexture](TerrainTools.TerrainPaintUtility.BeginPaintTexture.md) and [TerrainPaintUtility.CollectNormals](TerrainTools.TerrainPaintUtility.CollectNormals.md).  
  
 Additional resources: [PaintContext.destinationRenderTexture](TerrainTools.PaintContext-destinationRenderTexture.md), [PaintContext.sourceRenderTexture](TerrainTools.PaintContext-sourceRenderTexture.md)
