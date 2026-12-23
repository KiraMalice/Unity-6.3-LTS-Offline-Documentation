---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainCallbacks.HeightmapChangedCallback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainCallbacks.HeightmapChangedCallback.html"
source_sha256: d2bb8be07ab4856705f9250d14ad142148362b7ae009a6213f504d4a18c624c2
---

# [TerrainCallbacks](TerrainCallbacks.md).HeightmapChangedCallback

## Declaration

```csharp
public delegate void HeightmapChangedCallback(Terrain terrain,
RectInt heightRegion,
bool synched);
```

### Parameters

| Parameter | Description |
| --- | --- |
| terrain | The Terrain object that references a changed TerrainData asset. |
| heightRegion | The heightmap region that changed, in samples. |
| synched | Indicates whether the changes were fully synchronized back to CPU memory. |

### Description

Use this delegate type with [heightmapChanged](TerrainCallbacks-heightmapChanged.md) to monitor all changes to the Terrain heightmap.
