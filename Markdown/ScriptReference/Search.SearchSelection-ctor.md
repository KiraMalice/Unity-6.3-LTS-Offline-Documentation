---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchSelection-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchSelection-ctor.html"
source_sha256: dc79a926e9f2d33097e28221749dbdb3d642cc143cd23710550616afcef712b3
---

# SearchSelection Constructor

## Declaration

```csharp
public SearchSelection(IList<int> selection,
Search.ISearchList filteredItems);
```

## Declaration

```csharp
public SearchSelection(IEnumerable<SearchItem> items);
```

### Parameters

| Parameter | Description |
| --- | --- |
| selection | Current list of selected SearchItem indices. |
| filteredItems | List of SearchItems displayed in Search. |
| items | Filtered items. |

### Description

Creates a new SearchSelection.
