---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchColumn.Enumerate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchColumn.Enumerate.html"
source_sha256: 142ab544cb302712f5e6078984fd3aca10faa17011b0a21b6f1acb08df2986c9
---

# [SearchColumn](Search.SearchColumn.md).Enumerate

## Declaration

```csharp
public static List<SearchColumn> Enumerate(Search.SearchContext context,
IEnumerable<SearchItem> items);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | Search context. |
| items | Items for which to fetch a set of columns. |

### Returns

**List<SearchColumn>**
Search columns.

### Description

Enumerate a set of columns for a variety of search items.

This funciton would essentially be used with [SearchProvider.fetchColumns](Search.SearchProvider-fetchColumns.md).
