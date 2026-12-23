---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.TerrainPaintUtilityEditor.DrawBrushPreview.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.TerrainPaintUtilityEditor.DrawBrushPreview.html"
source_sha256: c961b5d16490966d4b8da6ed1457843eb736a1a2ca29e44978a98e31df7c2920
---

# [TerrainPaintUtilityEditor](TerrainTools.TerrainPaintUtilityEditor.md).DrawBrushPreview(PaintContext,BrushPreview,Texture,BrushTransform,Material,int)

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| heightmapPC | PaintContext describing the heightmap from which to build the preview mesh. |
| previewTexture | Specifies Whether to build the mesh using the source or destination render texture in heightmapPC. |
| brushTexture | The brush texture to preview. |
| brushXform | Describes the position and orientation of the brush. |
| proceduralMaterial | Material used to render the preview. |
| materialPassIndex | Material pass to render. |

### Description

Draws a Terrain brush preview mesh from a heightmap PaintContext using the provided procedural material.

The heightmapPC is used to build the mesh. To ensure that the preview is rendered on the mesh, the heightmapPC must contain an area around the brush.
To facilitate proper transformation of brush UV space, this method sets up the brush transforms in the material.
Important: The material provided must support procedural mesh generation in the vertex shader using the shader functions provided in TerrainPreview.cginc. A default implementation of the material is provided by GetDefaultBrushPreviewMaterial().  
  
 Additional resources: [TerrainPaintUtilityEditor.GetDefaultBrushPreviewMaterial](TerrainTools.TerrainPaintUtilityEditor.GetDefaultBrushPreviewMaterial.md) and [PaintContext](TerrainTools.PaintContext.md).
