---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainData.DirtyHeightmapRegion.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainData.DirtyHeightmapRegion.html"
source_sha256: cf7ca7757b8d7c28ad272800bece24e5b92bb62459905af2f23dedcece9f9055
---

# [TerrainData](TerrainData.md).DirtyHeightmapRegion

## Declaration

```csharp
public void DirtyHeightmapRegion(RectInt region,
TerrainHeightmapSyncControl syncControl);
```

### Parameters

| Parameter | Description |
| --- | --- |
| region | The rectangular region to mark as dirty. |
| syncControl | Controls how CPU synchronization is performed. |

### Description

Marks the specified part of the heightmap as dirty.

Use this function only after you manually change the GPU part of the heightmap texture by rendering into it, or by using [Graphics.CopyTexture](Graphics.CopyTexture.md). Use the `syncControl` parameter to control how you want Unity to perform CPU synchronization. Unity queues the reading back of unsynchronized data (height data, LOD data, or both) until the next call to [SyncHeightmap](TerrainData.SyncHeightmap.md).  
  
If the current active [RenderTexture](RenderTexture.md) contains your changes, and you want to copy a part of it into the heightmap texture, use [CopyActiveRenderTextureToHeightmap](TerrainData.CopyActiveRenderTextureToHeightmap.md) instead.  
  
This function sends out the OnTerrainChanged message with [TerrainChangedFlags.Heightmap](TerrainChangedFlags.Heightmap.md) if you pass [TerrainHeightmapSyncControl.HeightAndLod](TerrainHeightmapSyncControl.HeightAndLod.md) to the `syncControl` parameter. If you pass TerrainHeightmapSyncControl.Height to the `syncControl` parameter, it sends out the OnTerrainChanged message with [TerrainChangedFlags.DelayedHeightmapUpdate](TerrainChangedFlags.DelayedHeightmapUpdate.md).
