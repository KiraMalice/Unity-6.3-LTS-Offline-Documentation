---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainData.GetHeights.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainData.GetHeights.html"
source_sha256: 3191fd2a8cb20561ff131df273c785d66f2059c334c36f22d11cfa3d8fdd0e76
---

# [TerrainData](TerrainData.md).GetHeights

## Declaration

```csharp
public float[,] GetHeights(int xBase,
int yBase,
int width,
int height);
```

### Parameters

| Parameter | Description |
| --- | --- |
| xBase | First index of heightmap samples to retrieve along the Terrain's x axis. |
| yBase | First index of heightmap samples to retrieve along the Terrain's z axis. |
| width | Number of samples to retrieve along the Terrain's x axis. |
| height | Number of samples to retrieve along the Terrain's z axis. |

### Description

Gets an array of heightmap samples.

Returns a two dimensional array of heightmap samples. The samples are represented as float values ranging from 0 to 1. The array has the dimensions [height,width] and is indexed as [y,x].
