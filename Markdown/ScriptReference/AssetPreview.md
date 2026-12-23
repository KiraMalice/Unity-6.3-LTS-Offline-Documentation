---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetPreview.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetPreview.html"
source_sha256: 1e42cfb0923514c6d7c47c0d3e2083e7d6ff33aa7cd1cf3de983ea9010aa9926
---

# AssetPreview

class in
UnityEditor

## Declaration

```csharp

```

### Description

Utility for fetching asset previews by instance ID of assets, See [AssetPreview.GetAssetPreview](AssetPreview.GetAssetPreview.md). Since previews are loaded asynchronously methods are provided for requesting if all previews have been fully loaded, see [AssetPreview.IsLoadingAssetPreviews](AssetPreview.IsLoadingAssetPreviews.md). Loaded previews are stored in a cache, the size of the cache can be controlled by calling [AssetPreview.SetPreviewTextureCacheSize].

You can use the methods in this class in the following ways:
- For a rendered preview use [AssetPreview.GetAssetPreview](AssetPreview.GetAssetPreview.md).
- For a small per-object icon use [AssetPreview.GetMiniThumbnail](AssetPreview.GetMiniThumbnail.md) (note: a Texture2D returns the full-size texture, not a thumbnail).
- For a generic type icon use [AssetPreview.GetMiniTypeThumbnail](AssetPreview.GetMiniTypeThumbnail.md).
- For an optimized, path-based icon use[AssetDatabase.GetCachedIcon](AssetDatabase.GetCachedIcon.md).

### Static Methods

| Method | Description |
| --- | --- |
| [GetAssetPreview](AssetPreview.GetAssetPreview.md) | Returns a rendered preview texture for an asset. This is the large image shown in the Project window grid view. |
| [GetMiniThumbnail](AssetPreview.GetMiniThumbnail.md) | Obtains a small icon for a specific object instance. |
| [GetMiniTypeThumbnail](AssetPreview.GetMiniTypeThumbnail.md) | Obtains the generic icon for the given type. |
| [IsLoadingAssetPreview](AssetPreview.IsLoadingAssetPreview.md) | Checks whether the preview for a specific asset is still loading. Previews load asynchronously, so poll this and repaint when it finishes. |
| [IsLoadingAssetPreviews](AssetPreview.IsLoadingAssetPreviews.md) | Checks whether any requested previews are still loading. Previews load asynchronously, so poll this and repaint when they finish. |
| [SetPreviewTextureCacheSize](AssetPreview.SetPreviewTextureCacheSize.md) | Set the asset preview cache to a size that can hold all visible previews on the screen at once. |
