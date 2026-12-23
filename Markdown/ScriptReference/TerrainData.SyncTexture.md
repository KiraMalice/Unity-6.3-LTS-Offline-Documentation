---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainData.SyncTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainData.SyncTexture.html"
source_sha256: 16a329516d2c1fbf496a33b56f01ceb883a52c213a9b20f7584361c3853b667c
---

# [TerrainData](TerrainData.md).SyncTexture

## Declaration

```csharp
public void SyncTexture(string textureName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| textureName | The name of the Terrain texture to synchronize. |

### Description

Performs synchronization queued by previous calls to [CopyActiveRenderTextureToTexture](TerrainData.CopyActiveRenderTextureToTexture.md) and [DirtyTextureRegion](TerrainData.DirtyTextureRegion.md), which makes CPU data of the Terrain textures up to date.
