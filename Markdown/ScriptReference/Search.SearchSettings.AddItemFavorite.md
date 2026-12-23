---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchSettings.AddItemFavorite.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchSettings.AddItemFavorite.html"
source_sha256: 9ef6c0da0c2aff23bca9f99bbedb471c4e52764c7caef048ab20aa2a388c5eac
---

# [SearchSettings](Search.SearchSettings.md).AddItemFavorite

## Declaration

```csharp
public static void AddItemFavorite(Search.SearchItem item);
```

### Parameters

| Parameter | Description |
| --- | --- |
| item | Item to be marked as a favorite. |

### Description

Mark a search item as a favorite.

Favorite items always show up first in the search view. These items are assigned a very low score, making them ordered first by the system.
