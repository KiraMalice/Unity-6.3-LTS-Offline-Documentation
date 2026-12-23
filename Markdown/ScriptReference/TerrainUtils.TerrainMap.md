---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainUtils.TerrainMap.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainUtils.TerrainMap.html"
source_sha256: bf9719894cfb157fc7f59d89d03d354db895a5cb9ab68ff50c107de6a812783b
---

# TerrainMap

class in
UnityEngine.TerrainUtils

/

Implemented in:[UnityEngine.TerrainModule](UnityEngine.TerrainModule.md)

## Declaration

```csharp

```

### Description

Type for mapping 2D (X,Z) tile coordinates to a [Terrain](Terrain.md) object.

### Properties

| Property | Description |
| --- | --- |
| [terrainTiles](TerrainUtils.TerrainMap-terrainTiles.md) | Mapping from TileCoord to Terrain. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetTerrain](TerrainUtils.TerrainMap.GetTerrain.md) | Retrieves the Terrain object corresponding to the tile coordinates (tileX,tileZ). |

### Static Methods

| Method | Description |
| --- | --- |
| [CreateFromConnectedNeighbors](TerrainUtils.TerrainMap.CreateFromConnectedNeighbors.md) | Creates a TerrainMap from the neighbors connected to the origin Terrain. |
| [CreateFromPlacement](TerrainUtils.TerrainMap.CreateFromPlacement.md) | Creates a TerrainMap from the positions of all active Terrains. |
