---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.PaintContext.GetTerrain.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.PaintContext.GetTerrain.html"
source_sha256: c41cb1c1a48bc67754d7fa04158d691954ce6cfb0cad0371f514024fa5c48ed3
---

# [PaintContext](TerrainTools.PaintContext.md).GetTerrain

## Declaration

```csharp
public Terrain GetTerrain(int terrainIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| terrainIndex | Index of the terrain. |

### Returns

**Terrain**
Returns the Terrain object.

### Description

Retrieves a Terrain from the PaintContext.

When painting across a border, the PaintContext can refer to several Terrain tiles.
GetTerrain is used to access those Terrain tiles.
terrainIndex must be between 0 and [PaintContext.terrainCount](TerrainTools.PaintContext-terrainCount.md) - 1.
Additional resources: [PaintContext.GetClippedPixelRectInTerrainPixels](TerrainTools.PaintContext.GetClippedPixelRectInTerrainPixels.md) and [PaintContext.GetClippedPixelRectInRenderTexturePixels](TerrainTools.PaintContext.GetClippedPixelRectInRenderTexturePixels.md).
