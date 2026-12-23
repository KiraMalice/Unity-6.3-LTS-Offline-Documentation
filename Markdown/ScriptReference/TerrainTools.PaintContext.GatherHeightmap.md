---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.PaintContext.GatherHeightmap.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.PaintContext.GatherHeightmap.html"
source_sha256: a76810f78393eb4c10876d5705480e5741f93cf6ea4429cbdb4e78715eb27d09
---

# [PaintContext](TerrainTools.PaintContext.md).GatherHeightmap

## Declaration

```csharp
public void GatherHeightmap();
```

### Description

Gathers the heightmap information into `sourceRenderTexture`.

This function collects the heightmap data from all Terrain tiles in the PaintContext into `sourceRenderTexture`.  
  
 This function is called internally by [TerrainPaintUtility.BeginPaintHeightmap](TerrainTools.TerrainPaintUtility.BeginPaintHeightmap.md).  
  
 Additional resources: [PaintContext.ScatterHeightmap](TerrainTools.PaintContext.ScatterHeightmap.md).
