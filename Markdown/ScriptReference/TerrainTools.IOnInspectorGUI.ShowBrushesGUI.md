---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.IOnInspectorGUI.ShowBrushesGUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.IOnInspectorGUI.ShowBrushesGUI.html"
source_sha256: de87886008a4b0f3628677cb451d3a2526e7294f5a2f60a3d3d2462c0f13ecb6
---

# [IOnInspectorGUI](TerrainTools.IOnInspectorGUI.md).ShowBrushesGUI

## Declaration

```csharp
public void ShowBrushesGUI(int spacing,
TerrainTools.BrushGUIEditFlags flags,
int textureResolutionPerTile);
```

### Parameters

| Parameter | Description |
| --- | --- |
| spacing | Pixel spacing for the brush GUI controls. |
| flags | Specifies which brush controls to display in the Terrain tool UI. |
| textureResolutionPerTile | The resolution per Terrain tile of the Texture, which the tool is editing. Unity uses this value to calculate Brush size limits. |

### Description

Displays the default controls for the brush in the tool inspector.

If the tool is editing multiple Textures on a Terrain, textureResolutionPerTile is the largest resolution among them.
Additional resources: [IOnPaint.brushSize](TerrainTools.IOnPaint-brushSize.md) and [IOnPaint.brushStrength](TerrainTools.IOnPaint-brushStrength.md).
