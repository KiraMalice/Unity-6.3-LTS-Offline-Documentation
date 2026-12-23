---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.PaintContext.Gather.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.PaintContext.Gather.html"
source_sha256: be410bc49570d669c6cc992496fc226382a6a31ff6f8ebf748029f44d8c5745b
---

# [PaintContext](TerrainTools.PaintContext.md).Gather

## Declaration

```csharp
public void Gather(Func<ITerrainInfo,Texture> terrainSource,
Color defaultColor,
Material blitMaterial,
int blitPass,
Action<ITerrainInfo> beforeBlit,
Action<ITerrainInfo> afterBlit);
```

### Parameters

| Parameter | Description |
| --- | --- |
| terrainSource | A function that returns the Texture data to collect from each Terrain. |
| defaultColor | The default color for `sourceRenderTexture`. |
| blitMaterial | The material used to copy the data. If null, the default blit material is used. |
| blitPass | The material pass used to copy the data. |
| beforeBlit | An optional action to call before copying from each Terrain. The default is null. |
| afterBlit | An optional action to call after copying from each Terrain. The default is null. |

### Description

Gathers user-specified Texture data into `sourceRenderTexture`.

This function collects Texture data from all Terrain tiles in the PaintContext, and merges that data into `sourceRenderTexture`.
The `terrainSource` function specifies what data to collect from each Terrain.
Gather assumes that the Texture data, which `terrainSource` returns, is mapped over the Terrain tile in a manner similar to the Heightmap and Alphamaps.  
  
First, the function clears `sourceRenderTexture` to `defaultColor`.  
Then, it uses the following steps to gather each Terrain in the PaintContext:  
1) Calls `terrainSource` to retrieve the Texture.  
2) Calls `beforeBlit`.  
3) Uses `blitMaterial` and `blitPass` to copy The Texture into `sourceRenderTexture`.  
4) Calls `afterBlit`.  
  
Additional resources: [PaintContext](TerrainTools.PaintContext.md), [PaintContext.Scatter](TerrainTools.PaintContext.Scatter.md).
