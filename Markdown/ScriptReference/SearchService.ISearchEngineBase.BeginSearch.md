---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SearchService.ISearchEngineBase.BeginSearch.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SearchService.ISearchEngineBase.BeginSearch.html"
source_sha256: 1d708fa2655909c99f65ae28e4647ab799389cc423858ce75be9b124c4bfd1bb
---

# [ISearchEngineBase](SearchService.ISearchEngineBase.md).BeginSearch

## Declaration

```csharp
public void BeginSearch(SearchService.ISearchContext context,
string query);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | The search context. |
| query | The query string used for the search. |

### Description

A function called at the beginning of each search.

A search is performed every time the search query is modified. This function is not called for [IObjectSelectorEngines](SearchService.IObjectSelectorEngine.md).  
  
Additional resources: [ISearchEngineBase.EndSearch](SearchService.ISearchEngineBase.EndSearch.md), [ISearchEngineBase.BeginSession](SearchService.ISearchEngineBase.BeginSession.md), [ISearchEngineBase.EndSession](SearchService.ISearchEngineBase.EndSession.md).
