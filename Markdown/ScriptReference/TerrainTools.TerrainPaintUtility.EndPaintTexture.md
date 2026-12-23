---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.TerrainPaintUtility.EndPaintTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.TerrainPaintUtility.EndPaintTexture.html"
source_sha256: df766d11ce83ac30839d1cebd56915228eb4d5bce13c4902c2b866e52fc323bb
---

# [TerrainPaintUtility](TerrainTools.TerrainPaintUtility.md).EndPaintTexture

## Declaration

```csharp
public static void EndPaintTexture(TerrainTools.PaintContext ctx,
string editorUndoName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| ctx | The texture paint context to complete. |
| editorUndoName | Unique name used for the undo stack. |

### Description

Helper function to complete a texture alphamap modification.

Once the modified data is written to [PaintContext.destinationRenderTexture](TerrainTools.PaintContext-destinationRenderTexture.md), call this function to copy the modifications back to the original Terrain tiles.
This function also signals Unity to recalculate the basemap.
This function will also release all allocated resources in the PaintContext.  
  
 Additional resources: [TerrainPaintUtility.BeginPaintTexture](TerrainTools.TerrainPaintUtility.BeginPaintTexture.md), [PaintContext](TerrainTools.PaintContext.md), and [PaintContext.ScatterAlphamap](TerrainTools.PaintContext.ScatterAlphamap.md).
