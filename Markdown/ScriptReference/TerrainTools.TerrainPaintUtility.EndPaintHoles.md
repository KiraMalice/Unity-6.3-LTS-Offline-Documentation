---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.TerrainPaintUtility.EndPaintHoles.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.TerrainPaintUtility.EndPaintHoles.html"
source_sha256: f9358813f4de55f631d91aadcb6fb1978c4e9c9df3a278877a869485839499e2
---

# [TerrainPaintUtility](TerrainTools.TerrainPaintUtility.md).EndPaintHoles

## Declaration

```csharp
public static void EndPaintHoles(TerrainTools.PaintContext ctx,
string editorUndoName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| ctx | The Terrain holes PaintContext to complete. |
| editorUndoName | Unique name used for the undo stack. |

### Description

Helper function to complete a Terrain holes modification.

Once the modified data is written to [PaintContext.destinationRenderTexture](TerrainTools.PaintContext-destinationRenderTexture.md), call this function to copy the modifications back to the original Terrain tiles.
This function also instructs Unity to update the dirty regions of the Terrain holes data in each of the affected Terrain tiles, so as to update collision and physics.
This function will also release all allocated resources in the PaintContext.  
  
 See [TerrainPaintUtility.BeginPaintHoles](TerrainTools.TerrainPaintUtility.BeginPaintHoles.md), [PaintContext](TerrainTools.PaintContext.md), and [PaintContext.ScatterHoles](TerrainTools.PaintContext.ScatterHoles.md).
