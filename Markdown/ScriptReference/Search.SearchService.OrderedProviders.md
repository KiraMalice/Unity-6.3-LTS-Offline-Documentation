---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchService.OrderedProviders.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchService.OrderedProviders.html"
source_sha256: 89eaf8541231d169330e3fdea36a755be81caec72ec6d6649c8a6ed2bae256b3
---

# [SearchService](Search.SearchService.md).OrderedProviders

## Declaration

```csharp
public static IEnumerable<SearchProvider> OrderedProviders;
```

### Description

Returns the list of search providers sorted by priority.

```csharp
// Print providers by their search priority when a query is executed.
foreach (var provider in SearchService.OrderedProviders)
    Debug.Log($"[{provider.priority}] {provider.name} ({provider.id})");
```
