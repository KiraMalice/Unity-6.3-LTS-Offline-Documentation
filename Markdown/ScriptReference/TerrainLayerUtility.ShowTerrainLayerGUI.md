---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainLayerUtility.ShowTerrainLayerGUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainLayerUtility.ShowTerrainLayerGUI.html"
source_sha256: 90a41bc836e5bc5bc8d37fa6e3a4e454fe0eafb91e0dae9810ed96bf781de2f5
---

# [TerrainLayerUtility](TerrainLayerUtility.md).ShowTerrainLayerGUI

## Declaration

```csharp
public static void ShowTerrainLayerGUI(Terrain terrain,
TerrainLayer terrainLayer,
ref Editor terrainLayerEditor,
ITerrainLayerCustomUI customGUI);
```

### Parameters

| Parameter | Description |
| --- | --- |
| terrain | The Terrain from which the Terrain Layer originates. |
| terrainLayer | The Terrain Layer object to show the Inspector for. |
| terrainLayerEditor | Reference to a variable of type [Editor](Editor.md) in which Unity caches the Terrain Layer Inspector object. |
| customGUI | The custom Terrain Layer GUI object. |

### Description

This helper function shows the Terrain Layer Inspector GUI nested inside the current Inspector GUI.

Additional resources: [ITerrainLayerCustomUI](ITerrainLayerCustomUI.md), [Editor.DrawFoldoutInspector](Editor.DrawFoldoutInspector.md).
