---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.TerrainPaintUtility.BeginPaintHoles.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.TerrainPaintUtility.BeginPaintHoles.html"
source_sha256: a00cfd358e61c1941115d9eb766b382c40bd114e4110a2080dfd43bb86084dc4
---

# [TerrainPaintUtility](TerrainTools.TerrainPaintUtility.md).BeginPaintHoles

## Declaration

```csharp
public static TerrainTools.PaintContext BeginPaintHoles(Terrain terrain,
Rect boundsInTerrainSpace,
int extraBorderPixels = 0,
bool fillOutsideTerrain = true);
```

### Parameters

| Parameter | Description |
| --- | --- |
| terrain | Reference Terrain tile. |
| boundsInTerrainSpace | The region in Terrain space to edit. |
| extraBorderPixels | Number of extra border pixels required. |
| fillOutsideTerrain | Whether to fill empty space outside of Terrain tiles with data from the nearest tile. |

### Returns

**PaintContext**
PaintContext that contains the combined Terrain holes data for the specified region.

### Description

Helper function to set up a PaintContext for modifying the Terrain holes of one or more Terrain tiles.

BeginPaintHoles identifies all of the Terrain holes pixels that are within `extraBorderPixels` of the bounds rectangle.
The search is performed across adjacent connected Terrain tiles.
The pixels are collected into a temporary render texture and stored in [PaintContext.sourceRenderTexture](TerrainTools.PaintContext-sourceRenderTexture.md).  
  
 After you call this function, you can write new values into [PaintContext.destinationRenderTexture](TerrainTools.PaintContext-destinationRenderTexture.md) to modify the Terrain holes.
Then, you may complete the modification by calling [TerrainPaintUtility.EndPaintHoles](TerrainTools.TerrainPaintUtility.EndPaintHoles.md) to copy the modified data back to the Terrain tiles.
Alteratively, you may cancel the modification by calling [TerrainPaintUtility.ReleaseContextResources](TerrainTools.TerrainPaintUtility.ReleaseContextResources.md) to release the RenderTexture resources.  
  
 Additional resources: [TerrainPaintUtility.EndPaintHoles](TerrainTools.TerrainPaintUtility.EndPaintHoles.md) and [PaintContext](TerrainTools.PaintContext.md).
