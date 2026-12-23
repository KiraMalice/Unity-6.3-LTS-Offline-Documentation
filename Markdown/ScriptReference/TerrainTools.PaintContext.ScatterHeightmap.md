---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.PaintContext.ScatterHeightmap.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.PaintContext.ScatterHeightmap.html"
source_sha256: f0d43c8fd6899ed4ccf53c86ea50dabad872018d04b199cb9a822f1f5d7abb84
---

# [PaintContext](TerrainTools.PaintContext.md).ScatterHeightmap

## Declaration

```csharp
public void ScatterHeightmap(string editorUndoName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| editorUndoName | Unique name used for the undo stack. |

### Description

Applies an edited heightmap PaintContext by copying modifications back to the source Terrain tiles.

Once the edits to a PaintContext are complete, the modified data in `destinationRenderTexture` must be applied to the textures stored in each Terrain.
ScatterHeightmap will perform this copy, and mark the modified areas for normal map update next frame.
This function will also create a delayed action to rebuild collision, physics, pixel error metrics, visibility bounding boxes, and grass, tree, and detail positions.  
  
 This function is called internally by [TerrainPaintUtility.EndPaintHeightmap](TerrainTools.TerrainPaintUtility.EndPaintHeightmap.md).  
  
 Additional resources: [PaintContext.GatherHeightmap](TerrainTools.PaintContext.GatherHeightmap.md) and [PaintContext.ApplyDelayedActions](TerrainTools.PaintContext.ApplyDelayedActions.md).
