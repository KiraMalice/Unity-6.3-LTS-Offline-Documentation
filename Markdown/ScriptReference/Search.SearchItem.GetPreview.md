---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchItem.GetPreview.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchItem.GetPreview.html"
source_sha256: 49c414c26bad34f4ea2e99c4ca8099094ec23002f00bba9fbe931fa53858ad7a
---

# [SearchItem](Search.SearchItem.md).GetPreview

## Declaration

```csharp
public Texture2D GetPreview(Search.SearchContext context,
Vector2 size,
Search.FetchPreviewOptions options,
bool cacheThumbnail);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | Search context used to fetch the preview. |
| size | Indicates the size of the desired preview. |
| options | Indicates the options used to fetch various preview types. |
| cacheThumbnail | Indicates if the preview thumbnail should be cached for next time. |

### Returns

**Texture2D**
Returns the generated preview 2D texture.

### Description

Gets the search item preview if available, otherwise the preview is fetched at this time.
