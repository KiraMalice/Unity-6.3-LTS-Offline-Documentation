---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainHeightmapSyncControl.None.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainHeightmapSyncControl.None.html"
source_sha256: 033ecb968a27cc778e4cec8a63dc762ee90f1de1c14224ec3460d6b6752e6096
---

# [TerrainHeightmapSyncControl](TerrainHeightmapSyncControl.md).None

## Declaration

```csharp

```

### Description

Does not synchronize the height data nor the LOD data.

This option forces the tessellation level to maximum on the modified heightmap region. Use [TerrainData.SyncHeightmap](TerrainData.SyncHeightmap.md) afterward to readback height data from the heightmap texture, and rectify the tessellation.
