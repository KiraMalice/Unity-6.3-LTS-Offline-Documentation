---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchService.Providers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchService.Providers.html"
source_sha256: 0a635e38540c16f712a2da8dafe791d94f08c2103ce7275fd9ece0b199cb6df7
---

# [SearchService](Search.SearchService.md).Providers

## Declaration

```csharp
public static List<SearchProvider> Providers;
```

### Description

Returns the list of all search providers (active or not).

```csharp
// Print special search providers
foreach (var provider in SearchService.Providers.Where(p => p.isExplicitProvider))
    Debug.Log($"Special Search Provider {provider.name} ({provider.id})");
```
