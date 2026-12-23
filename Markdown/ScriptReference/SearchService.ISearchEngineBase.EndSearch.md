---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SearchService.ISearchEngineBase.EndSearch.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SearchService.ISearchEngineBase.EndSearch.html"
source_sha256: 5e0b13802a17448250412983c6f6edae5c1d7448e9f4afea00f226973337b39c
---

# [ISearchEngineBase](SearchService.ISearchEngineBase.md).EndSearch

## Declaration

```csharp
public void EndSearch(SearchService.ISearchContext context);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | The search context. |

### Description

A function called at the end of a search.

A search is performed every time the search query is modified. This function is not called for [IObjectSelectorEngines](SearchService.IObjectSelectorEngine.md).  
  
Additional resources: [ISearchEngineBase.BeginSearch](SearchService.ISearchEngineBase.BeginSearch.md), [ISearchEngineBase.BeginSession](SearchService.ISearchEngineBase.BeginSession.md), [ISearchEngineBase.EndSession](SearchService.ISearchEngineBase.EndSession.md).
