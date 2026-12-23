---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TileBaseEditor.RenderStaticPreview.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TileBaseEditor.RenderStaticPreview.html"
source_sha256: c8d13c787570a1d6101681f95d5a2bf1482801fdfdd65dbf94e1b1d4c738d4f9
---

# [TileBaseEditor](TileBaseEditor.md).RenderStaticPreview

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

Creates a texture preview for rendering the [TileBase](Tilemaps.TileBase.md) asset preview.
