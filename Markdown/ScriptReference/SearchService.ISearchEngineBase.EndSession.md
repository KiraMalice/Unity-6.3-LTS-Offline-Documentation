---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SearchService.ISearchEngineBase.EndSession.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SearchService.ISearchEngineBase.EndSession.html"
source_sha256: a4951dbc91931ef093eb8e47a132122e5a646c4eb3e51f1e15ca64c771bae3e3
---

# [ISearchEngineBase](SearchService.ISearchEngineBase.md).EndSession

## Declaration

```csharp
public void EndSession(SearchService.ISearchContext context);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | The search context. |

### Description

A function called at the end of a search session.

Depending on the type of engine (ISceneSearchEngine, [IProjectSearchEngine](SearchService.IProjectSearchEngine.md), [IObjectSelectorEngine](SearchService.IObjectSelectorEngine.md)), a search session ends at different times. For ISceneSearchEngine and [IProjectSearchEngine](SearchService.IProjectSearchEngine.md), a search session ends when the query is cleared.   
  
For [IObjectSelectorEngine](SearchService.IObjectSelectorEngine.md), there are two possibilities:

1. The session ends when the selector is closed (see [ISelectorEngine.SelectObject](SearchService.ISelectorEngine.SelectObject.md)).
2. The session ends forcefully because another selector will be opened, in which case the current selector needs to be closed because the [ObjectSelector](EditorGUIUtility.ShowObjectPicker.md) API does not support concurrent selectors. See [ObjectSelectorSearchEndSessionModes.CloseSelector](SearchService.ObjectSelectorSearchEndSessionModes.CloseSelector.md) for an example.

This function is not called again until the next search session ends.  
  
Additional resources: [ISearchEngineBase.BeginSession](SearchService.ISearchEngineBase.BeginSession.md), [ISearchEngineBase.BeginSearch](SearchService.ISearchEngineBase.BeginSearch.md), [ISearchEngineBase.EndSearch](SearchService.ISearchEngineBase.EndSearch.md).
