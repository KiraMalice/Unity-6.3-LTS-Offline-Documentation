---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.TerrainPaintTool_1.OnSceneGUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.TerrainPaintTool_1.OnSceneGUI.html"
source_sha256: 272e494d18617e8fd8f72a776c4308f37d442f907f7ba8c886ed34ea40e850df
---

# [TerrainPaintTool<T0>](TerrainTools.TerrainPaintTool_1.md).OnSceneGUI

## Declaration

```csharp
public void OnSceneGUI(Terrain terrain,
TerrainTools.IOnSceneGUI editContext);
```

### Parameters

| Parameter | Description |
| --- | --- |
| terrain | Active Terrain object. |
| editContext | Interface for communication between Editor and Paint tools. |

### Description

Custom terrain tool OnSceneGUI callback.

Unity calls this method to run tool-specific scene UI and behavior.  
  
 Additional resources: [Editor.OnSceneGUI](Editor.OnSceneGUI.md), [SceneView](SceneView.md), TerrainPaintTool\_1.OnRenderBrushPreview.
