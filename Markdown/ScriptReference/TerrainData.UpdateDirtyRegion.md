---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainData.UpdateDirtyRegion.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainData.UpdateDirtyRegion.html"
source_sha256: 120bcdb8b4e11fde61624c0e7e4c593d384baa53685ac897348bb41d58d8d5df
---

**Method group is Obsolete**

# [TerrainData](TerrainData.md).UpdateDirtyRegion

## Declaration

```csharp
Obsolete 


public void UpdateDirtyRegion(int x,
int y,
int width,
int height,
bool syncHeightmapTextureImmediately);
```

### Parameters

| Parameter | Description |
| --- | --- |
| x | Start X position of the dirty heightmap region. |
| y | Start Y position of the dirty heightmap region. |
| width | Width of the dirty heightmap region. |
| height | Width of the dirty heightmap region. |
| syncHeightmapTextureImmediately | Update immediately, instead of deferring the update. |

### Description

Triggers an update to integrate modifications done to the heightmap outside of unity.

This function is obsolete. Use either [CopyActiveRenderTextureToHeightmap](TerrainData.CopyActiveRenderTextureToHeightmap.md) or [DirtyHeightmapRegion](TerrainData.DirtyHeightmapRegion.md) instead.  
  
Invoke this function whenever custom Terrain heightmap paint tools modify the heightmap, to let Unity integrate the changes such as physics and collision updates.
