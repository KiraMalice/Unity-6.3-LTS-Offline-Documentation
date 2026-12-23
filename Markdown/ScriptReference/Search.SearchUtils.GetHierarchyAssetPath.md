---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchUtils.GetHierarchyAssetPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchUtils.GetHierarchyAssetPath.html"
source_sha256: 8310b4090450778b4b8cdb60ee11da99ab23a6e816a53430749137b3b2542211
---

# [SearchUtils](Search.SearchUtils.md).GetHierarchyAssetPath

## Declaration

```csharp
public static string GetHierarchyAssetPath(GameObject gameObject,
bool prefabOnly);
```

### Parameters

| Parameter | Description |
| --- | --- |
| gameObject | GameObject to find the scene path. |
| prefabOnly | If true, will return a path only if the GameObject is a prefab. |

### Returns

**string**
Returns the path of a scene or prefab.

### Description

Get the path of the scene (or prefab) containing a GameObject.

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
