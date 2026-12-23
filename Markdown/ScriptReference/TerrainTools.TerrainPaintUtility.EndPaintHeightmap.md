---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.TerrainPaintUtility.EndPaintHeightmap.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.TerrainPaintUtility.EndPaintHeightmap.html"
source_sha256: f6d9d7a8024c07678e40a5f94b94e17f4ef2b6f8e9a90abe843714a99645aaf1
---

# [TerrainPaintUtility](TerrainTools.TerrainPaintUtility.md).EndPaintHeightmap

## Declaration

```csharp
public static void EndPaintHeightmap(TerrainTools.PaintContext ctx,
string editorUndoName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| ctx | The heightmap paint context to complete. |
| editorUndoName | Unique name used for the undo stack. |

### Description

Helper function to complete a heightmap modification.

Once the modified data is written to [PaintContext.destinationRenderTexture](TerrainTools.PaintContext-destinationRenderTexture.md), call this function to copy the modifications back to the original Terrain tiles.
This function also signals Unity to update the dirty regions in each of the affected heightmaps, to update collision and physics.
This function will also release all allocated resources in the PaintContext.  
  
 See [TerrainPaintUtility.BeginPaintHeightmap](TerrainTools.TerrainPaintUtility.BeginPaintHeightmap.md), [PaintContext](TerrainTools.PaintContext.md), and [PaintContext.ScatterHeightmap](TerrainTools.PaintContext.ScatterHeightmap.md).
