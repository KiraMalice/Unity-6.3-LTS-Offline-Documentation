---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.TerrainPaintUtility.BeginPaintTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.TerrainPaintUtility.BeginPaintTexture.html"
source_sha256: 70cb8e8d957eae387de1df9f6fead75e8c9609b1b9a3e5b7d9561afec4f81a5e
---

# [TerrainPaintUtility](TerrainTools.TerrainPaintUtility.md).BeginPaintTexture

## Declaration

```csharp
public static TerrainTools.PaintContext BeginPaintTexture(Terrain terrain,
Rect boundsInTerrainSpace,
TerrainLayer inputLayer,
int extraBorderPixels = 0,
bool fillOutsideTerrain = true);
```

### Parameters

| Parameter | Description |
| --- | --- |
| terrain | Reference Terrain tile. |
| inputLayer | Selects the alphamap to paint. |
| boundsInTerrainSpace | The region in terrain space to edit. |
| extraBorderPixels | Number of extra border pixels required. |
| fillOutsideTerrain | Whether to fill empty space outside of Terrain tiles with data from the nearest tile. |

### Returns

**PaintContext**
PaintContext containing the combined alphamap data for the specified region.

### Description

Helper function to set up a PaintContext for modifying the alphamap of one or more Terrain tiles.

BeginPaintTexture identifies all of the alphamap pixels that are within `extraBorderPixels` of the bounds rectangle.
The search is performed across adjacent connected Terrain tiles.
The pixels are collected into a temporary render texture and stored in [PaintContext.sourceRenderTexture](TerrainTools.PaintContext-sourceRenderTexture.md).  
  
 After calling this function, you may modify the alphamap by writing the new values into [PaintContext.destinationRenderTexture](TerrainTools.PaintContext-destinationRenderTexture.md).
Then, you may complete the modification by calling [TerrainPaintUtility.EndPaintTexture](TerrainTools.TerrainPaintUtility.EndPaintTexture.md) to copy the modified data back to the Terrain tiles.
Alteratively, you may cancel the modification by calling [TerrainPaintUtility.ReleaseContextResources](TerrainTools.TerrainPaintUtility.ReleaseContextResources.md) to release the RenderTexture resources.  
  
 Additional resources: [TerrainPaintUtility.EndPaintTexture](TerrainTools.TerrainPaintUtility.EndPaintTexture.md) and [PaintContext](TerrainTools.PaintContext.md).
