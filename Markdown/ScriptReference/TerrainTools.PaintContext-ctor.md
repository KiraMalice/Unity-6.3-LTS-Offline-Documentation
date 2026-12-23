---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.PaintContext-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.PaintContext-ctor.html"
source_sha256: 442f484ed2cd026d1f97b9733691a3e45fc55623f349ec49d432e707899ab3aa
---

# PaintContext Constructor

## Declaration

```csharp
public PaintContext(Terrain terrain,
RectInt pixelRect,
int targetTextureWidth,
int targetTextureHeight,
bool sharedBoundaryTexel = true,
bool fillOutsideTerrain = true);
```

### Parameters

| Parameter | Description |
| --- | --- |
| terrain | Terrain that defines terrain space for this PaintContext. |
| pixelRect | Pixel rectangle to edit in the target terrain texture. |
| targetTextureWidth | Width of the target terrain texture (per Terrain). |
| targetTextureHeight | Height of the target terrain texture (per Terrain). |
| sharedBoundaryTexel | Whether to stretch the Textures so that edge texels lie on the Terrain boundary, and are shared with connected Terrains. |
| fillOutsideTerrain | Whether to fill empty space outside of the Terrain tiles with data from the nearest tile. |

### Description

Creates a new PaintContext, to edit a target texture on a Terrain, in a region defined by pixelRect.

This constructor finds all Terrain tiles that touch the pixelRect, searching across adjacent connected Terrain tiles.
It also calculates the relevant regions on each Terrain, as well as the transforms between them.  
  
 Additional resources: [PaintContext](TerrainTools.PaintContext.md).
