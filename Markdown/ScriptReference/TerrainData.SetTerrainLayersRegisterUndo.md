---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainData.SetTerrainLayersRegisterUndo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainData.SetTerrainLayersRegisterUndo.html"
source_sha256: f226768cb0aa5ce789528ef2c3a2b639ea193fcc67b4eedb405c4dd8bba76b38
---

# [TerrainData](TerrainData.md).SetTerrainLayersRegisterUndo

## Declaration

```csharp
public void SetTerrainLayersRegisterUndo(TerrainLayer[] terrainLayers,
string undoName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| terrainLayers | The Terrain Layer assets to set. |
| undoName | The name of the Editor's undo action. |

### Description

This function sets the [terrainLayers](TerrainData-terrainLayers.md) property, and in addition, registers the action to the Editor's undo stack.

This function is only available in the Editor.
