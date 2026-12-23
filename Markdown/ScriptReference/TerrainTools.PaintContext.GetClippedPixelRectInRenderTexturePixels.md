---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.PaintContext.GetClippedPixelRectInRenderTexturePixels.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.PaintContext.GetClippedPixelRectInRenderTexturePixels.html"
source_sha256: 3d0c3956db6aa6f04a2fdb2e70356068f5e717bd53243a84ab6fb69b107ef03f
---

# [PaintContext](TerrainTools.PaintContext.md).GetClippedPixelRectInRenderTexturePixels

## Declaration

```csharp
public RectInt GetClippedPixelRectInRenderTexturePixels(int terrainIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| terrainIndex | Index of the Terrain. |

### Returns

**RectInt**
Returns the clipped pixel rectangle.

### Description

Retrieves the clipped pixel rectangle for a Terrain, relative to the PaintContext render textures.

When painting across a border, the PaintContext can refer to several Terrain tiles.
GetClippedPixelRectInTerrainPixels returns the [PaintContext.pixelRect](TerrainTools.PaintContext-pixelRect.md) clipped to the specified Terrain, in the pixel coordinates of [PaintContext.sourceRenderTexture](TerrainTools.PaintContext-sourceRenderTexture.md) and [PaintContext.destinationRenderTexture](TerrainTools.PaintContext-destinationRenderTexture.md).
terrainIndex must be between 0 and [PaintContext.terrainCount](TerrainTools.PaintContext-terrainCount.md) - 1.
Additional resources: [PaintContext.GetTerrain](TerrainTools.PaintContext.GetTerrain.md).
