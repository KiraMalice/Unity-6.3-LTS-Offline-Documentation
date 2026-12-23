---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainUtils.TerrainMap.CreateFromConnectedNeighbors.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainUtils.TerrainMap.CreateFromConnectedNeighbors.html"
source_sha256: 992a72d0b0cf7fe245cce6ae3ce1e3e2071325715af6c4efbf151ab878c8dee9
---

# [TerrainMap](TerrainUtils.TerrainMap.md).CreateFromConnectedNeighbors(Terrain,System.Predicate<Terrain>,bool)

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| originTerrain | Terrain that is given tile coordinate (0,0). |
| filter | Filter to apply when populating the map. If null, no filter is applied. |
| fullValidation | Validate the Terrain map. Default is true. |

### Returns

**void**
The resulting Terrain map. Can return null when no Terrain objects pass the filter.

### Description

Creates a [TerrainMap](TerrainUtils.TerrainMap.md) from the neighbors connected to the origin Terrain.

Creates a [TerrainMap](TerrainUtils.TerrainMap.md) of all the Terrain neighbors connected to the origin Terrain that pass the filter validation.
