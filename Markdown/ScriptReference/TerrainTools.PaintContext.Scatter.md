---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.PaintContext.Scatter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.PaintContext.Scatter.html"
source_sha256: de54accff61f1a249df0455973f46eb8318f1d83d0d86d4d8c9cdc5337de674f
---

# [PaintContext](TerrainTools.PaintContext.md).Scatter

## Declaration

```csharp
public void Scatter(Func<ITerrainInfo,RenderTexture> terrainDest,
Material blitMaterial,
int blitPass,
Action<ITerrainInfo> beforeBlit,
Action<ITerrainInfo> afterBlit);
```

### Parameters

| Parameter | Description |
| --- | --- |
| terrainDest | Function returning the RenderTexture to be written for each Terrain. |
| blitMaterial | The material used to copy the data. If null, the default blit material is used. |
| blitPass | The material pass used to copy the data. Its default value is 0. |
| beforeBlit | An optional action to call before copying to each Terrain. |
| afterBlit | An optional action to call after copying to each Terrain. |

### Description

Applies an edited PaintContext by copying modifications back to user-specified RenderTextures for the source Terrain tiles.

After the edits to a PaintContext are complete, this function applies the modified data in `destinationRenderTexture` to the data stored for each Terrain.
Scatter performs this copy to a set of RenderTextures, which is specified by `terrainDest`.  
  
This function uses the following steps to scatter to each Terrain in the PaintContext:  
1) Calls `terrainDest` to retrieve the target RenderTexture.  
2) Calls `beforeBlit`.  
3) Uses `blitMaterial` and `blitPass` to copy the `destinationRenderTexture` into the target RenderTexture.  
4) Calls `afterBlit`.  
  
Additional resources: [PaintContext](TerrainTools.PaintContext.md), [PaintContext.Gather](TerrainTools.PaintContext.Gather.md).
