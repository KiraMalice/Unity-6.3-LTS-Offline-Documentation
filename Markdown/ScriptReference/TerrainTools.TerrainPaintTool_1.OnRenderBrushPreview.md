---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.TerrainPaintTool_1.OnRenderBrushPreview.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.TerrainPaintTool_1.OnRenderBrushPreview.html"
source_sha256: d38daa6815b6742e823b7dfa62fe601c03d7a23a7c51a64c09dc3641ef345d62
---

# [TerrainPaintTool<T0>](TerrainTools.TerrainPaintTool_1.md).OnRenderBrushPreview

## Declaration

```csharp
public void OnRenderBrushPreview(Terrain terrain,
TerrainTools.IOnSceneGUI editContext);
```

### Parameters

| Parameter | Description |
| --- | --- |
| terrain | Active Terrain object. |
| editContext | Interface for communication between Editor and Paint tools. |

### Description

Use this method to implement custom tool preview and UI behavior that will only render while the mouse is within the [SceneView](SceneView.md) bounds or while you're actively using this tool.

Unity calls this method when the mouse is within the [SceneView](SceneView.md) viewport bounds, and the EditorGUIUtility.hotControl is set to 0 or to the [Terrain](Terrain.md) control ID provided by the [IOnSceneGUI](TerrainTools.IOnSceneGUI.md) context instance. This is usually when no other tools are active, or when you're actively using this tool.  
  
 Additional resources: [Editor.OnSceneGUI](Editor.OnSceneGUI.md), [SceneView](SceneView.md), TerrainPaintTool\_1.OnSceneGUI, EditorGUIUtility.hotControl, [GUIUtility.hotControl](GUIUtility-hotControl.md).
