---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.PaintContext.GatherHoles.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.PaintContext.GatherHoles.html"
source_sha256: abd5a28bd2eb89a07fb0d144320ccf4ddfb37809ce0d75bbb9e9c213b44d6163
---

# [PaintContext](TerrainTools.PaintContext.md).GatherHoles

## Declaration

```csharp
public void GatherHoles();
```

### Description

Gathers the Terrain holes information into `sourceRenderTexture`.

This function collects the Terrain holes data from all Terrain tiles in the Paint Context, and saves the information in `sourceRenderTexture`.  
  
 This function is called internally by [TerrainPaintUtility.BeginPaintHoles](TerrainTools.TerrainPaintUtility.BeginPaintHoles.md).  
  
 Additional resources: [PaintContext.ScatterHoles](TerrainTools.PaintContext.ScatterHoles.md).
