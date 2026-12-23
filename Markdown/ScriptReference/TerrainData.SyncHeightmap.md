---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainData.SyncHeightmap.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainData.SyncHeightmap.html"
source_sha256: 036749520a515e8d480d073fd7424c0e14ae1ce2d45786147f031a8d75e1ed87
---

# [TerrainData](TerrainData.md).SyncHeightmap

## Declaration

```csharp
public void SyncHeightmap();
```

### Description

Performs synchronization queued by previous calls to [CopyActiveRenderTextureToHeightmap](TerrainData.CopyActiveRenderTextureToHeightmap.md) and [DirtyHeightmapRegion](TerrainData.DirtyHeightmapRegion.md), which makes the height data and LOD data used for tessellation up to date.
