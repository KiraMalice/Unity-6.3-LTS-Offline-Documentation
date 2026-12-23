---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.PaintContext.Cleanup.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.PaintContext.Cleanup.html"
source_sha256: dd54d0699bbefee7f341882f9aab17d8d36ce7f36257e3724e04511ed87a704b
---

# [PaintContext](TerrainTools.PaintContext.md).Cleanup

## Declaration

```csharp
public void Cleanup(bool restoreRenderTexture);
```

### Parameters

| Parameter | Description |
| --- | --- |
| restoreRenderTexture | When true, indicates that this function restores RenderTexture.active |

### Description

Releases the allocated resources of this PaintContext.

This function releases the `sourceRenderTexture` and `destinationRenderTexture`.
When restoreRenderTexture is true, it also restores RenderTexture.active to the value saved as \_oldRenderTexture.
This function is called internally by [TerrainPaintUtility.EndPaintHeightmap](TerrainTools.TerrainPaintUtility.EndPaintHeightmap.md), [TerrainPaintUtility.EndPaintTexture](TerrainTools.TerrainPaintUtility.EndPaintTexture.md) and [TerrainPaintUtility.ReleaseContextResources](TerrainTools.TerrainPaintUtility.ReleaseContextResources.md).
