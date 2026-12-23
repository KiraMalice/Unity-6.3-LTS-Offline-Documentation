---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainUtils.TerrainMap.CreateFromPlacement.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainUtils.TerrainMap.CreateFromPlacement.html"
source_sha256: fcf8f24c5d37f4c30d97b6995654f4b1fc12ccdf7060b010c6c533476524ce94
---

# [TerrainMap](TerrainUtils.TerrainMap.md).CreateFromPlacement(Terrain,System.Predicate<Terrain>,bool)

## Declaration

```csharp

```

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| originTerrain | Defines the grid origin and size, as well as group id if no filter is specified. |
| gridOrigin | Origin of the grid. |
| gridSize | Size of the grid. Typically takes the terrain size.x and size.z. |
| filter | Filter to be applied when populating the map. If null, the filter will fall back to matching terrains in the same group as the origin. |
| fullValidation | Validate the Terrain map. Default is true. |

### Returns

**void**
The resulting Terrain map. Can return null when no Terrain objects pass the filter.

### Description

Creates a [TerrainMap](TerrainUtils.TerrainMap.md) from the positions of all active Terrains.

Creates a [TerrainMap](TerrainUtils.TerrainMap.md) of all the loaded Terrain objects that pass the filter validation.
