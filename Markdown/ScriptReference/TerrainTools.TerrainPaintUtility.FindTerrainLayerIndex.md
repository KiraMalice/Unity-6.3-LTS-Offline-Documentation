---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.TerrainPaintUtility.FindTerrainLayerIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.TerrainPaintUtility.FindTerrainLayerIndex.html"
source_sha256: 2840c6313f2bcfc661595832acf64a7ef37a6f804c236af3fe477fbb76948a15
---

# [TerrainPaintUtility](TerrainTools.TerrainPaintUtility.md).FindTerrainLayerIndex

## Declaration

```csharp
public static int FindTerrainLayerIndex(Terrain terrain,
TerrainLayer inputLayer);
```

### Parameters

| Parameter | Description |
| --- | --- |
| terrain | Terrain tile. |
| inputLayer | Terrain layer to search for. |

### Returns

**int**
Returns the index of the terrain layer if it exists or -1 if it doesn't exist.

### Description

Finds the index of a TerrainLayer in a Terrain tile.
