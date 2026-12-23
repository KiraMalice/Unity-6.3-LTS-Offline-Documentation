---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchService.GetActiveProviders.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchService.GetActiveProviders.html"
source_sha256: 972052f3585cb3beb7e4e14e04144c3a040a315170eb838d5ec965b77978b48a
---

# [SearchService](Search.SearchService.md).GetActiveProviders

## Declaration

```csharp
public static IEnumerable<SearchProvider> GetActiveProviders();
```

### Returns

**IEnumerable<SearchProvider>**
Enumerate all active providers.

### Description

Returns all active providers.

Active providers can be found in the user search preferences. Globally active providers are the one that are assigned to new search context by default.
