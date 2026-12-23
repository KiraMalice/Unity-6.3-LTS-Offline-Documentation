---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SearchService.ISearchEngineBase.BeginSession.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SearchService.ISearchEngineBase.BeginSession.html"
source_sha256: 6adccab8abedbca341f10ad69335452b251379172da4a7468f272f339090975c
---

# [ISearchEngineBase](SearchService.ISearchEngineBase.md).BeginSession

## Declaration

```csharp
public void BeginSession(SearchService.ISearchContext context);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | The search context. |

### Description

A function called at the beginning of a search session.

A search session is started when a user inputs the first character in the search field. This function is not called again until the next search session is started.  
  
Additional resources: [ISearchEngineBase.EndSession](SearchService.ISearchEngineBase.EndSession.md), [ISearchEngineBase.BeginSearch](SearchService.ISearchEngineBase.BeginSearch.md), [ISearchEngineBase.EndSearch](SearchService.ISearchEngineBase.EndSearch.md).
