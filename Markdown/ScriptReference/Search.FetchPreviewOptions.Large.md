---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.FetchPreviewOptions.Large.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.FetchPreviewOptions.Large.html"
source_sha256: 523fffc589b7d53b5d4bc3a8a4672a3f0e6e471114b468b22e33a32acaa32375
---

# [FetchPreviewOptions](Search.FetchPreviewOptions.md).Large

## Declaration

```csharp

```

### Description

Indicates that the preview resolution should be higher than 256x256.

```csharp
static Texture2D FetchPreview(SearchItem item, SearchContext context, Vector2 size, FetchPreviewOptions options)
{
    var obj = ObjectFromItem(item);
    if (obj == null)
        return item.thumbnail;

    var assetPath = SearchUtils.GetHierarchyAssetPath(obj, true);
    if (string.IsNullOrEmpty(assetPath))
        return item.thumbnail;

    if (options.HasFlag(FetchPreviewOptions.Large))
    {
        if (AssetPreview.GetAssetPreview(obj) is Texture2D tex)
            return tex;
    }
    return GetAssetPreviewFromPath(assetPath, size, options);
}
```
