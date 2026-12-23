---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.TerrainPaintUtilityEditor.ShowDefaultPreviewBrush.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.TerrainPaintUtilityEditor.ShowDefaultPreviewBrush.html"
source_sha256: 75f8c19701e02d8e7e34892f73f9f2b76ff9e3d927efc58b725a974aebcab18a
---

# [TerrainPaintUtilityEditor](TerrainTools.TerrainPaintUtilityEditor.md).ShowDefaultPreviewBrush

## Declaration

```csharp
public static void ShowDefaultPreviewBrush(Terrain terrain,
Texture brushTexture,
float brushSize);
```

### Parameters

| Parameter | Description |
| --- | --- |
| terrain | Terrain object. |
| brushTexture | Brush texture. |
| brushSize | Brush size. |

### Description

Helper function to display a default preview brush with no rotation or custom materials.

This method determines the position on the Terrain object under the mouse and draws a brush preview at that position using the specified texture and brush size.
Additional resources: [TerrainPaintUtilityEditor.DrawBrushPreview](TerrainTools.TerrainPaintUtilityEditor.DrawBrushPreview.md)
