---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.TerrainPaintToolWithOverlaysBase.OnToolSettingsGUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.TerrainPaintToolWithOverlaysBase.OnToolSettingsGUI.html"
source_sha256: b1ec533c7ddfdf1cce26aaf380f77cbc98df5116f9771be10d654b7e1deeea02
---

# [TerrainPaintToolWithOverlaysBase](TerrainTools.TerrainPaintToolWithOverlaysBase.md).OnToolSettingsGUI

## Declaration

```csharp
public void OnToolSettingsGUI(Terrain terrain,
TerrainTools.IOnInspectorGUI editContext);
```

### Parameters

| Parameter | Description |
| --- | --- |
| terrain | Active Terrain object. |
| editContext | Interface used to communicate between Editor and Paint tools. |

### Description

Contains the IMGUI code for custom settings beyond the common settings.

If TerrainPaintToolWithOverlaysBase.HasToolSettings returns true, then there is custom code in this function. If not, then there is no custom code in this function.
