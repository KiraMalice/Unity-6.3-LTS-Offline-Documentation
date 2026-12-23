---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetPreview.GetAssetPreview.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetPreview.GetAssetPreview.html"
source_sha256: 97b26bb5c7a400695189148e1a7817282cbdfedecd8e12858e07dc08a96fed5f
---

# [AssetPreview](AssetPreview.md).GetAssetPreview

## Declaration

```csharp
public static Texture2D GetAssetPreview(Object asset);
```

### Parameters

| Parameter | Description |
| --- | --- |
| asset | The object to get a preview texture for. |

### Returns

**Texture2D**
A rendered preview texture for the given asset, or null if the preview is not yet ready.

### Description

Returns a rendered preview texture for an asset. This is the large image shown in the Project window grid view.

The preview is rendered on demand and loaded asynchronously, so this might return null until the preview is ready. Poll [AssetPreview.IsLoadingAssetPreview](AssetPreview.IsLoadingAssetPreview.md) and repaint when it finishes. Previews reflect the asset's real appearance (for example a material rendered on a sphere, or a texture with correct color interpretation), so unlike [AssetPreview.GetMiniThumbnail](AssetPreview.GetMiniThumbnail.md) a normal map or other non-color texture displays correctly. For an efficient, always-available icon instead of a rendered preview, see [AssetDatabase.GetCachedIcon](AssetDatabase.GetCachedIcon.md).
