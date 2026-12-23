---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchUtils.GetAssetThumbnailFromPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchUtils.GetAssetThumbnailFromPath.html"
source_sha256: 400163c85cc42b28882a8f898188f560d8a78dab5914f6ceb0ed0d37b1d3a02d
---

# [SearchUtils](Search.SearchUtils.md).GetAssetThumbnailFromPath

## Declaration

```csharp
public static Texture2D GetAssetThumbnailFromPath(string path);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | Asset path. |

### Returns

**Texture2D**
Thumbnail texture.

### Description

Returns a thumbnail texture to be used in the search view.

See [SearchProvider.fetchThumbnail](Search.SearchProvider-fetchThumbnail.md).
