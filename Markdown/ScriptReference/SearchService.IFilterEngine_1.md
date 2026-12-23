---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SearchService.IFilterEngine_1.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SearchService.IFilterEngine_1.html"
source_sha256: d657a8dba70939c358c42c9d7cf3f0222892b1432327a365f35c71f300f88903
---

# IFilterEngine<T0>

interface in
UnityEditor.SearchService

  

Implements interfaces:[ISearchEngineBase](SearchService.ISearchEngineBase.md)

## Declaration

```csharp

```

### Description

The base interface for search engines that implement a filter operation.

In a filter operation, the search engine must determine whether a single element satisfies the search query. This is the type of search that SearchService.Scene uses.

### Public Methods

| Method | Description |
| --- | --- |
| [Filter](SearchService.IFilterEngine_1.Filter.md) | This function checks whether or not the specified element satisfies the search query. |
