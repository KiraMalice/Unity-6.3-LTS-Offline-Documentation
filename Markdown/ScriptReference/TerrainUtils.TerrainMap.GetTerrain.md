---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainUtils.TerrainMap.GetTerrain.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainUtils.TerrainMap.GetTerrain.html"
source_sha256: e3e336e94989f70cc6a6e873d753fb7cb3912d1a4257b753f4b205cc2949b252
---

# [TerrainMap](TerrainUtils.TerrainMap.md).GetTerrain

## Declaration

```csharp
public Terrain GetTerrain(int tileX,
int tileZ);
```

### Parameters

| Parameter | Description |
| --- | --- |
| tileX | Tile X coordinate. |
| tileZ | Tile Z coordinate. |

### Returns

**Terrain**
Returns a valid [Terrain](Terrain.md) object if successful, null otherwise.

### Description

Retrieves the [Terrain](Terrain.md) object corresponding to the tile coordinates (tileX,tileZ).
