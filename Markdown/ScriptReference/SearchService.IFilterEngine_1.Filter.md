---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SearchService.IFilterEngine_1.Filter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SearchService.IFilterEngine_1.Filter.html"
source_sha256: 6fd697172b0cf810de8ffeca56ac869f3f9f2e8c925a4b3d27a8fd208edd543b
---

# [IFilterEngine<T0>](SearchService.IFilterEngine_1.md).Filter

## Declaration

```csharp
public bool Filter(SearchService.ISearchContext context,
string query,
T objectToFilter);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | The search context. |
| query | The query string used for the search. |
| objectToFilter | The element to test against the search query. |

### Returns

**bool**
True if the element satisfies the search query, false otherwise.

### Description

This function checks whether or not the specified element satisfies the search query.
