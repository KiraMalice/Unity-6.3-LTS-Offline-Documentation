---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.TerrainPaintUtility.CollectNormals.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.TerrainPaintUtility.CollectNormals.html"
source_sha256: 535d48875a7641964f25d9a0274e690dc9938032ba37be3fc057caf1e8a6ac8b
---

# [TerrainPaintUtility](TerrainTools.TerrainPaintUtility.md).CollectNormals

## Declaration

```csharp
public static TerrainTools.PaintContext CollectNormals(Terrain terrain,
Rect boundsInTerrainSpace,
int extraBorderPixels = 0,
bool fillOutsideTerrain = true);
```

### Parameters

| Parameter | Description |
| --- | --- |
| terrain | Reference Terrain tile. |
| boundsInTerrainSpace | The region in terrain space from which to collect normals. |
| extraBorderPixels | Number of extra border pixels required. |
| fillOutsideTerrain | Whether to fill empty space outside of Terrain tiles with data from the nearest tile. |

### Returns

**PaintContext**
PaintContext containing the combined normalmap data for the specified region.

### Description

Helper function to set up a PaintContext that collects mesh normal data from one or more Terrain tiles.

CollectNormals identifies all of the normalmap pixels that are within `extraBorderPixels` of the bounds rectangle.
The search is performed across adjacent connected Terrain tiles.
The pixels are collected into a temporary render texture and stored in [PaintContext.sourceRenderTexture](TerrainTools.PaintContext-sourceRenderTexture.md).  
  
 Important: there is no corresponding function to write modified normalmap data back to the Terrain tiles, because the normalmap is not stored; it is calculated from the heightmap.  
  
 Once you are done using the sourceRenderTexture, you must call [TerrainPaintUtility.ReleaseContextResources](TerrainTools.TerrainPaintUtility.ReleaseContextResources.md) to release the RenderTexture resources.  
  
 Additional resources: [PaintContext.GatherNormals](TerrainTools.PaintContext.GatherNormals.md) and [PaintContext](TerrainTools.PaintContext.md).
