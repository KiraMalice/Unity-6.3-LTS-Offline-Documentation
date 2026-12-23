---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainData.GetHoles.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainData.GetHoles.html"
source_sha256: dc23e26ddefd8dcedfae76e32d442461488739438c06f365302eb902900d07d2
---

# [TerrainData](TerrainData.md).GetHoles

## Declaration

```csharp
public bool[,] GetHoles(int xBase,
int yBase,
int width,
int height);
```

### Parameters

| Parameter | Description |
| --- | --- |
| xBase | First x index of Terrain holes samples to retrieve. |
| yBase | First y index of Terrain holes samples to retrieve. |
| width | Number of samples to retrieve along the Terrain holes x axis. |
| height | Number of samples to retrieve along the Terrain holes y axis. |

### Description

Gets an array of Terrain holes samples.

Returns a two-dimensional array of Terrain holes samples. The samples are represented as bool values: `true` for surface and `false` for hole. The array has the dimensions [height,width] and is indexed as [y,x].
