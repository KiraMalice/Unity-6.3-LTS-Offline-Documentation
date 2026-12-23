---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.PaintContext.GatherAlphamap.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.PaintContext.GatherAlphamap.html"
source_sha256: f0fbddef1d86624635599859aca0ecf3c8b547ea7db06dbd9039b5d84776d936
---

# [PaintContext](TerrainTools.PaintContext.md).GatherAlphamap

## Declaration

```csharp
public void GatherAlphamap(TerrainLayer inputLayer,
bool addLayerIfDoesntExist);
```

### Parameters

| Parameter | Description |
| --- | --- |
| inputLayer | TerrainLayer used for painting. |
| addLayerIfDoesntExist | Set to true to specify that the inputLayer is added to the terrain if it does not already exist. Set to false to specify that terrain layers are not added to the terrain. |

### Description

Gathers the alphamap information into `sourceRenderTexture`.

This function collects the alphamap data from all Terrain tiles in the PaintContext into `sourceRenderTexture`.  
  
 This function is called internally by [TerrainPaintUtility.BeginPaintTexture](TerrainTools.TerrainPaintUtility.BeginPaintTexture.md).  
  
 Additional resources: [PaintContext.ScatterAlphamap](TerrainTools.PaintContext.ScatterAlphamap.md).
