---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainHeightmapSyncControl.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainHeightmapSyncControl.html"
source_sha256: 463f850b893d57289b28fbbef1ce1b995d52ba8578848ddb9b6e2ec277e911bf
---

# TerrainHeightmapSyncControl

enumeration

## Declaration

```csharp

```

### Description

Controls what Terrain heightmap data to synchronize when there are changes to the heightmap texture.

Additional resources: [TerrainData.CopyActiveRenderTextureToHeightmap](TerrainData.CopyActiveRenderTextureToHeightmap.md), [TerrainData.DirtyHeightmapRegion](TerrainData.DirtyHeightmapRegion.md), [TerrainData.SyncHeightmap](TerrainData.SyncHeightmap.md).

### Properties

| Property | Description |
| --- | --- |
| [None](TerrainHeightmapSyncControl.None.md) | Does not synchronize the height data nor the LOD data. |
| [HeightOnly](TerrainHeightmapSyncControl.HeightOnly.md) | Synchronizes only height data of the heightmap texture from the GPU back to CPU memory. |
| [HeightAndLod](TerrainHeightmapSyncControl.HeightAndLod.md) | Synchronizes height data of the heightmap texture from the GPU back to CPU memory. Then computes LOD data, used for determining the tessellation level, from the height data. |
