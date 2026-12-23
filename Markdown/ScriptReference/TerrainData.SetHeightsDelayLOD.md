---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainData.SetHeightsDelayLOD.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainData.SetHeightsDelayLOD.html"
source_sha256: e8d02f8ea4307487b9d63b0efc54c0e8ec6ccbdbc74b203f3baca470b383bb0a
---

# [TerrainData](TerrainData.md).SetHeightsDelayLOD

## Declaration

```csharp
public void SetHeightsDelayLOD(int xBase,
int yBase,
float[,] heights);
```

### Parameters

| Parameter | Description |
| --- | --- |
| xBase | First x index of heightmap samples to set. |
| yBase | First y index of heightmap samples to set. |
| heights | Array of heightmap samples to set (values range from 0 to 1, array indexed as [y,x]). |

### Description

Sets an array of heightmap samples.

Sets heightmap data using a two dimensional array of heightmap samples. The samples are represented as float values ranging from 0 to 1. The area affected is defined by the array dimensions and starts at xBase and yBase. The heights array is indexed as [y,x].  
  
Unlike [TerrainData.SetHeights](TerrainData.SetHeights.md), this method does not update the LOD information for the terrain, or any trees/vegetation objects; this means the terrain may be temporarily rendered at an inappropriately high level of detail, but makes the method fast enough to be used in interactive editing scenarios. Once modifications to the terrain have been completed - for example, when the user releases the mouse button - call [TerrainData.SyncHeightmap](TerrainData.SyncHeightmap.md) to update all the LOD and vegetation information.
