---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SearchService.ISelectorEngine.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SearchService.ISelectorEngine.html"
source_sha256: c3cfa22ecf3cfbedb2e08f180c4fd08edf1babe99405c73b1fd479519d359e8b
---

# ISelectorEngine

interface in
UnityEditor.SearchService

  

Implements interfaces:[ISearchEngineBase](SearchService.ISearchEngineBase.md)

## Declaration

```csharp

```

### Description

The base interface for search engines that implement an object select operation.

In an object select operation, the search engine opens a window from which users can select from a list of items returned by a search query. The search engine is responsible for the windowing and the searching. SearchService.ObjectSelector uses this type of search.

### Public Methods

| Method | Description |
| --- | --- |
| [SelectObject](SearchService.ISelectorEngine.SelectObject.md) | This function is called when a window must be opened to perform a search and select operation. |
| [SetSearchFilter](SearchService.ISelectorEngine.SetSearchFilter.md) | This function is called when the initial search text for the object selector window is set. |
