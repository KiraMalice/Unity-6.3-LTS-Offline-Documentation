---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.TerrainPaintUtility.BeginPaintHeightmap.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.TerrainPaintUtility.BeginPaintHeightmap.html"
source_sha256: 7f3c3e973607cbad75174242d97d64623204ce9ea3945564ecec0804dbafddd9
---

# [TerrainPaintUtility](TerrainTools.TerrainPaintUtility.md).BeginPaintHeightmap

## Declaration

```csharp
public static TerrainTools.PaintContext BeginPaintHeightmap(Terrain terrain,
Rect boundsInTerrainSpace,
int extraBorderPixels = 0,
bool fillOutsideTerrain = true);
```

### Parameters

| Parameter | Description |
| --- | --- |
| terrain | Reference Terrain tile. |
| boundsInTerrainSpace | The region in terrain space to edit. |
| extraBorderPixels | Number of extra border pixels required. |
| fillOutsideTerrain | Whether to fill empty space outside of Terrain tiles with data from the nearest tile. |

### Returns

**PaintContext**
PaintContext containing the combined heightmap data for the specified region.

### Description

Helper function to set up a PaintContext for modifying the heightmap of one or more Terrain tiles.

BeginPaintHeightmap identifies all of the heightmap pixels that are within `extraBorderPixels` of the bounds rectangle.
The search is performed across adjacent connected Terrain tiles.
The pixels are collected into a temporary render texture and stored in [PaintContext.sourceRenderTexture](TerrainTools.PaintContext-sourceRenderTexture.md).  
  
 After calling this function, you may modify the heightmap by writing the new values into [PaintContext.destinationRenderTexture](TerrainTools.PaintContext-destinationRenderTexture.md).
Then, you may complete the modification by calling [TerrainPaintUtility.EndPaintHeightmap](TerrainTools.TerrainPaintUtility.EndPaintHeightmap.md) to copy the modified data back to the Terrain tiles.
Alteratively, you may cancel the modification by calling [TerrainPaintUtility.ReleaseContextResources](TerrainTools.TerrainPaintUtility.ReleaseContextResources.md) to release the RenderTexture resources.  
  
 Additional resources: [TerrainPaintUtility.EndPaintHeightmap](TerrainTools.TerrainPaintUtility.EndPaintHeightmap.md) and [PaintContext](TerrainTools.PaintContext.md).
