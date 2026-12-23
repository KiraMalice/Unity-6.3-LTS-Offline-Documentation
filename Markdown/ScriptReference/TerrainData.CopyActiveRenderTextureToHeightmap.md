---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainData.CopyActiveRenderTextureToHeightmap.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainData.CopyActiveRenderTextureToHeightmap.html"
source_sha256: 3b48544165264b692f4c601de26482ce81f0eca8764bf51a69784fb8a6c5914a
---

# [TerrainData](TerrainData.md).CopyActiveRenderTextureToHeightmap

## Declaration

```csharp
public void CopyActiveRenderTextureToHeightmap(RectInt sourceRect,
Vector2Int dest,
TerrainHeightmapSyncControl syncControl);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sourceRect | The part of the active Render Texture to copy. |
| dest | The X and Y coordinates of the heightmap texture to copy into. |
| syncControl | Controls how CPU synchronization is performed. |

### Description

Copies the specified part of the active [RenderTexture](RenderTexture.md) to the Terrain heightmap texture.

This functions calls [DirtyHeightmapRegion](TerrainData.DirtyHeightmapRegion.md) internally and sends out the OnTerrainChanged message accordingly.
The range of expected height values for the active [RenderTexture](RenderTexture.md) is between `0` and `0.5`. This is unlike [TerrainData.SetHeights](TerrainData.SetHeights.md), which expects height values between `0` and `1`.
Additional resources: [TerrainHeightmapSyncControl](TerrainHeightmapSyncControl.md), [DirtyHeightmapRegion](TerrainData.DirtyHeightmapRegion.md), [SyncHeightmap](TerrainData.SyncHeightmap.md).
