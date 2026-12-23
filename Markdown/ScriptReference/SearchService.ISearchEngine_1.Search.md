---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SearchService.ISearchEngine_1.Search.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SearchService.ISearchEngine_1.Search.html"
source_sha256: b5c62a2e2c22d82ece5ec79ea6b257d3a46bdbf6ad4206e4daba79c8e35ba393
---

# [ISearchEngine<T0>](SearchService.ISearchEngine_1.md).Search

## Declaration

```csharp
public IEnumerable<T> Search(SearchService.ISearchContext context,
string query,
Action<IEnumerable<T>> asyncItemsReceived);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | The search context. |
| query | The query string used for the search. |
| asyncItemsReceived | Callback used to return results asynchronously. |

### Returns

**IEnumerable<T>**
The initial search results, if any are available. If you want to return results asynchronously, and no results are available yet, return an empty list instead. If you return null, then Unity uses the default implementation.

### Description

This function returns an IEnumerable of items that satisfy the search query.

You can return items synchronously and asynchronously with this function. To return results synchronously, use the returned IEnumerable. To return results asynchronously, use the asyncItemsReceived callback that takes an IEnumerable as a parameter.  
  
To only return results asynchronously, return an empty IEnumerable. If you return null, the default Project search is used instead.
