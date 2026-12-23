---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.PaintContext.CreateFromBounds.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.PaintContext.CreateFromBounds.html"
source_sha256: 5641ca2040d8f07adbb93bb7dbf24eb88ae5e46382397e60a12dfbe1a1648f69
---

# [PaintContext](TerrainTools.PaintContext.md).CreateFromBounds

## Declaration

```csharp
public static TerrainTools.PaintContext CreateFromBounds(Terrain terrain,
Rect boundsInTerrainSpace,
int inputTextureWidth,
int inputTextureHeight,
int extraBorderPixels = 0,
bool sharedBoundaryTexel = true,
bool fillOutsideTerrain = true);
```

### Parameters

| Parameter | Description |
| --- | --- |
| terrain | Terrain that defines terrain space for this PaintContext. |
| boundsInTerrainSpace | Terrain space bounds to edit in the target terrain texture. |
| inputTextureWidth | Width of the input Terrain Texture for all connected Terrains. |
| inputTextureHeight | Height of the input Terrain Texture for all connected Terrains. |
| extraBorderPixels | Number of extra border pixels required. The default value is 0. |
| sharedBoundaryTexel | Whether to stretch the Textures so that edge texels lie on the Terrain boundary, and are shared with connected Terrains. |
| fillOutsideTerrain | Whether to fill empty space outside of the Terrain tiles with data from the nearest tile. |

### Description

Constructs a PaintContext that you can use to edit a texture on a Terrain, in the region defined by boundsInTerrainSpace and extraBorderPixels.

This function calculates a pixelRect from `boundsInTerrainSpace` and `extraBorderPixels`,
and then constructs a PaintContext from the pixelRect.  
  
 This function is called internally by [TerrainPaintUtility.BeginPaintHeightmap](TerrainTools.TerrainPaintUtility.BeginPaintHeightmap.md), [TerrainPaintUtility.BeginPaintTexture](TerrainTools.TerrainPaintUtility.BeginPaintTexture.md) and [TerrainPaintUtility.CollectNormals](TerrainTools.TerrainPaintUtility.CollectNormals.md).  
  
 Additional resources: [PaintContext](TerrainTools.PaintContext.md).
