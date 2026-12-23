---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ITerrainLayerCustomUI.OnTerrainLayerGUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ITerrainLayerCustomUI.OnTerrainLayerGUI.html"
source_sha256: b7b2c73b4cadd256bee4f21d3dd19fb2c8dfc57bd8e00a8dcb6a56860eb4b57c
---

# [ITerrainLayerCustomUI](ITerrainLayerCustomUI.md).OnTerrainLayerGUI

## Declaration

```csharp
public bool OnTerrainLayerGUI(TerrainLayer terrainLayer,
Terrain terrain);
```

### Parameters

| Parameter | Description |
| --- | --- |
| terrainLayer | The TerrainLayer object. |
| terrain | The Terrain object on which the TerrainLayer object, specified by the terrainLayer parameter, is selected. |

### Returns

**bool**
Return false to have Unity draw the default TerrainLayer inspector. Otherwise draw the custom GUI and return true.

### Description

Draws the custom GUI for the terrain layer.
