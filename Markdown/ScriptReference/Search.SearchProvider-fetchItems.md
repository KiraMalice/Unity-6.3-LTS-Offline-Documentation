---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchProvider-fetchItems.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchProvider-fetchItems.html"
source_sha256: dc42e7e43824809cde156e15f8f1e9b0454fa25fb25cabb33b6691c2a3f33386
---

# [SearchProvider](Search.SearchProvider.md).fetchItems

## Declaration

```csharp
public Func<SearchContext,List<SearchItem>,SearchProvider,object> fetchItems;
```

### Description

MANDATORY: Handler to get items for a given search context. The return value is an object that can be of type IEnumerable or IEnumerator. The enumeration of those objects should return SearchItems.

For different use cases see [SearchProvider](Search.SearchProvider.md), [SearchProvider.id](Search.SearchProvider-id.md), [SearchProvider.isExplicitProvider](Search.SearchProvider-isExplicitProvider.md), [SearchProvider.priority](Search.SearchProvider-priority.md).
