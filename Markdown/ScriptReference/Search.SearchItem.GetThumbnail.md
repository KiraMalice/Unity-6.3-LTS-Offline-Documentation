---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchItem.GetThumbnail.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchItem.GetThumbnail.html"
source_sha256: 26cbc170e51c246b2faa6707436098ae7e714159a7013e84165102b5db7222d4
---

# [SearchItem](Search.SearchItem.md).GetThumbnail

## Declaration

```csharp
public Texture2D GetThumbnail(Search.SearchContext context,
bool cacheThumbnail);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | Search context used to fetch the search item thumbnail. |
| cacheThumbnail | Indicates if the search item thumbnail should be cached for next time. |

### Returns

**Texture2D**
Returns the search item 2D texture.

### Description

Gets the search item thumbnail if available, otherwise the thumbnail is fetched at this time. The thumbnail is usually used in list view compared to the grid view.
