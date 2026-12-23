---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.TerrainPaintToolWithOverlaysBase.OnRenderBrushPreview.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.TerrainPaintToolWithOverlaysBase.OnRenderBrushPreview.html"
source_sha256: 78e93b0d37815963a17ff12a02c65fc8c523a8d43e6e4d66a1caa0a90f83145e
---

# [TerrainPaintToolWithOverlaysBase](TerrainTools.TerrainPaintToolWithOverlaysBase.md).OnRenderBrushPreview

## Declaration

```csharp
public void OnRenderBrushPreview(Terrain terrain,
TerrainTools.IOnSceneGUI editContext);
```

### Parameters

| Parameter | Description |
| --- | --- |
| terrain | Active Terrain object. |
| editContext | Interface used to communicate between Editor and Paint tools. |

### Description

Use this method to implement custom tool preview and UI behavior that only renders while the mouse is within the SceneView bounds or while you're actively using this tool.
