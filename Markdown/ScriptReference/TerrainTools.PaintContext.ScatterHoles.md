---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.PaintContext.ScatterHoles.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.PaintContext.ScatterHoles.html"
source_sha256: 2993174b1509d62240d6f493db20a3d1b0655ce04d4bf56aa4ad97a5cb89311f
---

# [PaintContext](TerrainTools.PaintContext.md).ScatterHoles

## Declaration

```csharp
public void ScatterHoles(string editorUndoName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| editorUndoName | Unique name used for the undo stack. |

### Description

Applies an edited Terrain holes PaintContext by copying modifications back to the source Terrain tiles.

Once the edits to a PaintContext are complete, the modified data in `destinationRenderTexture` must be applied to the textures stored in each Terrain.
ScatterHoles performs this copy.
This function will also create a delayed action to rebuild collision, physics, grass, trees and details.  
  
 This function is called internally by [TerrainPaintUtility.EndPaintHoles](TerrainTools.TerrainPaintUtility.EndPaintHoles.md).  
  
 Additional resources: [PaintContext.GatherHoles](TerrainTools.PaintContext.GatherHoles.md) and [PaintContext.ApplyDelayedActions](TerrainTools.PaintContext.ApplyDelayedActions.md).
