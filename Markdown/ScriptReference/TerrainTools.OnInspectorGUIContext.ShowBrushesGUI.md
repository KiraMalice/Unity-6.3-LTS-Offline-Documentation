---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.OnInspectorGUIContext.ShowBrushesGUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.OnInspectorGUIContext.ShowBrushesGUI.html"
source_sha256: 0e2f0d309a19185b19d808c4fef7d97e6213acf7c4da228683c81f1a79e2ff68
---

# [OnInspectorGUIContext](TerrainTools.OnInspectorGUIContext.md).ShowBrushesGUI

## Declaration

```csharp
public void ShowBrushesGUI(int spacing,
TerrainTools.BrushGUIEditFlags flags,
int textureResolutionPerTile);
```

### Parameters

| Parameter | Description |
| --- | --- |
| spacing | Indicate how much spacing to use in the GUILayout. |
| flags | Indicates which brush attributes to display. |
| textureResolutionPerTile | The height map resolution of the terrain. |

### Description

Calls on IMGUI code to create the inspector for showing terrain brushes. This takes in flags that allow the user to select which brush attributes to display, such as opacity, size, or all.
