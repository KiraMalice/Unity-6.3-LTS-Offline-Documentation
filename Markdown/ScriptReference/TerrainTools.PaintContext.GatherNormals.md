---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.PaintContext.GatherNormals.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.PaintContext.GatherNormals.html"
source_sha256: ce479dd9bda941640b6e36929f0821e8832d852aa71e959f3be2f77fc5b55dbf
---

# [PaintContext](TerrainTools.PaintContext.md).GatherNormals

## Declaration

```csharp
public void GatherNormals();
```

### Description

Gathers the normal information into `sourceRenderTexture`.

This function collects the terrain mesh normalmap data from all Terrain tiles in the PaintContext into `sourceRenderTexture`.  
  
 This function is called internally by [TerrainPaintUtility.CollectNormals](TerrainTools.TerrainPaintUtility.CollectNormals.md).  
  
 Important: There is no corresponding ScatterNormals function, because the normals are not stored, but calculated from the heightmap.  
  
 Additional resources: [PaintContext](TerrainTools.PaintContext.md), [PaintContext.GatherHeightmap](TerrainTools.PaintContext.GatherHeightmap.md)
