---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.TerrainPaintTool_1.OnPaint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.TerrainPaintTool_1.OnPaint.html"
source_sha256: 8cc21eefa01c639a096f2d6460d4b150bcf64f322dcc249593e841dffca9055b
---

# [TerrainPaintTool<T0>](TerrainTools.TerrainPaintTool_1.md).OnPaint

## Declaration

```csharp
public bool OnPaint(Terrain terrain,
TerrainTools.IOnPaint editContext);
```

### Parameters

| Parameter | Description |
| --- | --- |
| terrain | Active Terrain object. |
| editContext | Interface used to communicate between Editor and Paint tools. |

### Returns

**bool**
Return true to temporarily hide tree, grass, and detail layers on the terrain.

### Description

Custom terrain tool paint callback.

Unity calls this method when the mouse button is pressed or dragged, which is typically when a tool applies its modifications.
Some tools may instead want to apply their modifications in custom painting logic from within OnSceneGUI.
When the method returns true, the layers on top of the terrain, such as trees, grass, and other details, are not rendered.  
  
 Additional resources: [PaintContext](TerrainTools.PaintContext.md)
