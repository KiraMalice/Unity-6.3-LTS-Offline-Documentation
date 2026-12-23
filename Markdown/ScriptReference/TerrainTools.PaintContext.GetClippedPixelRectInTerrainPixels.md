---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.PaintContext.GetClippedPixelRectInTerrainPixels.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.PaintContext.GetClippedPixelRectInTerrainPixels.html"
source_sha256: 680b1e2f14883d64c4ab6d700ad195c75bb495707110f1d817b519203a7c05b0
---

# [PaintContext](TerrainTools.PaintContext.md).GetClippedPixelRectInTerrainPixels

## Declaration

```csharp
public RectInt GetClippedPixelRectInTerrainPixels(int terrainIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| terrainIndex | Index of the Terrain. |

### Returns

**RectInt**
Returns the clipped pixel rectangle.

### Description

Retrieves the clipped pixel rectangle for a Terrain.

When painting across a border, the PaintContext can refer to several Terrain tiles.
GetClippedPixelRectInTerrainPixels returns the [PaintContext.pixelRect](TerrainTools.PaintContext-pixelRect.md) clipped to the specified Terrain, in the pixel coordinates of the target texture on that Terrain.
terrainIndex must be between 0 and [PaintContext.terrainCount](TerrainTools.PaintContext-terrainCount.md) - 1.
Additional resources: [PaintContext.GetTerrain](TerrainTools.PaintContext.GetTerrain.md), [PaintContext.targetTextureWidth](TerrainTools.PaintContext-targetTextureWidth.md), and [PaintContext.targetTextureHeight](TerrainTools.PaintContext-targetTextureHeight.md).
