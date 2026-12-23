---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SearchService.ISearchEngine_1.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SearchService.ISearchEngine_1.html"
source_sha256: 3178fce9688fd3c3d282b9a4760a00b9254b91f1fc656fbb6b369b94134e5064
---

# ISearchEngine<T0>

interface in
UnityEditor.SearchService

  

Implements interfaces:[ISearchEngineBase](SearchService.ISearchEngineBase.md)

## Declaration

```csharp

```

### Description

The base interface for search engines that implement a search operation.

In a search operation, the search engine is responsible for providing all the elements that satisfy the search query. This is the type of search used by SearchService.Project.

### Public Methods

| Method | Description |
| --- | --- |
| [Search](SearchService.ISearchEngine_1.Search.md) | This function returns an IEnumerable of items that satisfy the search query. |
