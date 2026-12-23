---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainData.DirtyTextureRegion.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainData.DirtyTextureRegion.html"
source_sha256: f32d890dcfe76832a7bcd041a574b9c3902c3cd4c8196db206e3c80f1867797d
---

# [TerrainData](TerrainData.md).DirtyTextureRegion

## Declaration

```csharp
public void DirtyTextureRegion(string textureName,
RectInt region,
bool allowDelayedCPUSync);
```

### Parameters

| Parameter | Description |
| --- | --- |
| textureName | The name of the Terrain texture. |
| region | The rectangular region to mark as dirty. |
| allowDelayedCPUSync | Specifies whether to allow delayed CPU synchronization of the texture. |

### Description

Marks the specified part of the Terrain texture as dirty.

Use this function only after you manually change the GPU part of the Terrain texture, such as by using [Graphics.CopyTexture](Graphics.CopyTexture.md). Set the `allowDelayedCPUSync` parameter to `true` if you want Unity to perform immediate synchronization of the CPU part. If you set it to `false`, Unity queues the reading back of the dirty region until the next call to [SyncTexture](TerrainData.SyncTexture.md).  
  
If the current active [RenderTexture](RenderTexture.md) contains your changes, and you want to copy a part of it into the Terrain texture, use [CopyActiveRenderTextureToTexture](TerrainData.CopyActiveRenderTextureToTexture.md) instead.
