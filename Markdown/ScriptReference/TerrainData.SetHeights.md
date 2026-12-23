---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainData.SetHeights.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainData.SetHeights.html"
source_sha256: 7a23a756b954eb2236db1eb8d8bbfb54cf0694f540258de0b82c32e1dc379260
---

# [TerrainData](TerrainData.md).SetHeights

## Declaration

```csharp
public void SetHeights(int xBase,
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
  
This method recomputes all the LOD and vegetation information for the terrain on each call, which can be computationally expensive. In interactive editing scenarios, it may be better to call [TerrainData.SetHeightsDelayLOD](TerrainData.SetHeightsDelayLOD.md) instead, followed by [TerrainData.SyncHeightmap](TerrainData.SyncHeightmap.md) when the user completes an editing action.
