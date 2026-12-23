---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.TerrainPaintUtilityEditor.UpdateTerrainDataUndo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.TerrainPaintUtilityEditor.UpdateTerrainDataUndo.html"
source_sha256: 9cc9e9565a7453cdff25983685d91b91936ba3ebe433ee06ec1f4ae4a98aa614
---

# [TerrainPaintUtilityEditor](TerrainTools.TerrainPaintUtilityEditor.md).UpdateTerrainDataUndo

## Declaration

```csharp
public static void UpdateTerrainDataUndo(TerrainData terrainData,
string undoName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| terrainData | Terrain data object. |
| undoName | The name of the undo operation. |

### Description

Updates the undo stack with a terrain operation.

This method adds a new terrain operation to the undo stack, so the operation can be undone and revert the terrain's data to its previous state.
