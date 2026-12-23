---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.PaintContext.ScatterAlphamap.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.PaintContext.ScatterAlphamap.html"
source_sha256: e46538769eb0bfc423906c9983d5238e8c8a2f9b09e95f11db2109770517fbce
---

# [PaintContext](TerrainTools.PaintContext.md).ScatterAlphamap

## Declaration

```csharp
public void ScatterAlphamap(string editorUndoName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| editorUndoName | Unique name used for the undo stack. |

### Description

Applies an edited alphamap PaintContext by copying modifications back to the source Terrain tiles.

Once the edits to a PaintContext are complete, the modified data in `destinationRenderTexture` must be applied to the textures stored in each Terrain.
ScatterAlphamap will perform this copy, and re-normalize the other alphamap channels to maintain a sum of 1.
This function will also create a delayed action to rebuild the basemap LOD texture.  
  
 This function is called internally by [TerrainPaintUtility.EndPaintTexture](TerrainTools.TerrainPaintUtility.EndPaintTexture.md).  
  
 Additional resources: [PaintContext.GatherAlphamap](TerrainTools.PaintContext.GatherAlphamap.md) and [PaintContext.ApplyDelayedActions](TerrainTools.PaintContext.ApplyDelayedActions.md).
