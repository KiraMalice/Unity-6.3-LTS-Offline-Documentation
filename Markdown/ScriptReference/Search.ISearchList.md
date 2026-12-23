---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.ISearchList.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.ISearchList.html"
source_sha256: b3b8f2986ef265b055823583a79aaf8da982a8ffa54e3f60e05a02861a10affd
---

# ISearchList

interface in
UnityEditor.Search

## Declaration

```csharp

```

### Description

A search list represents a collection of search results that is filled.

```csharp
public static IEnumerable<SearchItem> YieldResults()
{
    ISearchList results = SearchService.Request("*.cs");
    foreach (var result in results)
        yield return result;
}
```

### Properties

| Property | Description |
| --- | --- |
| [context](Search.ISearchList-context.md) | Any valid search context that is used to track async search requests. It can be null. |
| [pending](Search.ISearchList-pending.md) | Indicates if the search request is still running and might return more results asynchronously. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddItems](Search.ISearchList.AddItems.md) | Add new items to the search list. |
| [Fetch](Search.ISearchList.Fetch.md) | Yields search items until the search query is finished. |
| [GetRange](Search.ISearchList.GetRange.md) | Return a subset of items. |
| [InsertRange](Search.ISearchList.InsertRange.md) | Insert new search items in the current list. |
| [Select](Search.ISearchList.Select.md) | Enumerate search items and transform them while they are being fetched. |
