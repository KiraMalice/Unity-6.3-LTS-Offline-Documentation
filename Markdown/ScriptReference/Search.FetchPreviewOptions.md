---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.FetchPreviewOptions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.FetchPreviewOptions.html"
source_sha256: 4fa58a98762651392cf655ce87fa82ab0096b674e49a7ed972fd46116070efcd
---

# FetchPreviewOptions

enumeration

## Declaration

```csharp

```

### Description

Options for the search provider on how the preview should be fetched.

These options are used by the [SearchProvider.fetchPreview](Search.SearchProvider-fetchPreview.md) functor.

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

### Properties

| Property | Description |
| --- | --- |
| [None](Search.FetchPreviewOptions.None.md) | No options are defined. |
| [Preview2D](Search.FetchPreviewOptions.Preview2D.md) | Indicates that the search provider should generate a 2D preview. |
| [Preview3D](Search.FetchPreviewOptions.Preview3D.md) | Indicates that the search provider should generate a 3D preview. |
| [Normal](Search.FetchPreviewOptions.Normal.md) | Indicates that the preview size should be around 128x128. |
| [Large](Search.FetchPreviewOptions.Large.md) | Indicates that the preview resolution should be higher than 256x256. |
