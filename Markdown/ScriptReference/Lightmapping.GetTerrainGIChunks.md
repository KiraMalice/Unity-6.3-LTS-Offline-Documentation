---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Lightmapping.GetTerrainGIChunks.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Lightmapping.GetTerrainGIChunks.html"
source_sha256: c68e80ca3a2d851a5116560691ce8873288ee40e6519219f0ff2c5c45796bd74
---

# [Lightmapping](Lightmapping.md).GetTerrainGIChunks

## Declaration

```csharp
public static void GetTerrainGIChunks(Terrain terrain,
ref int numChunksX,
ref int numChunksY);
```

### Parameters

| Parameter | Description |
| --- | --- |
| terrain | The terrain. |
| numChunksX | Number of chunks in terrain width. |
| numChunksY | Number of chunks in terrain length. |

### Description

Get how many chunks the terrain is divided into for GI baking.
