---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TileEditor.RenderStaticPreview.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TileEditor.RenderStaticPreview.html"
source_sha256: bcc144c1d22e12fe7357c34ebc351b192325af8627c048d7a3cb5c5ecee4a0c6
---

# [TileEditor](TileEditor.md).RenderStaticPreview

## Declaration

```csharp
public Texture2D RenderStaticPreview(string assetPath,
Object[] subAssets,
int width,
int height);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assetPath | The asset to operate on. |
| subAssets | An array of all Assets at assetPath. |
| width | Width of the created texture. |
| height | Height of the created texture. |

### Returns

**Texture2D**
Generated texture or null.

### Description

Creates a texture preview for rendering the [Tile](WSA.Tile.md) asset preview.
