---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchService.GetProvider.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchService.GetProvider.html"
source_sha256: 685924cb0bcdae5eb449be042d389321c82b4f0de4c09570f17c2f02d5c3e4cd
---

# [SearchService](Search.SearchService.md).GetProvider

## Declaration

```csharp
public static Search.SearchProvider GetProvider(string providerId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| providerId | Unique ID of the search provider. |

### Returns

**SearchProvider**
The matching search provider.

### Description

Returns the data of a search provider given its ID.

```csharp
var menuProvider = SearchService.GetProvider("menu");
Debug.Assert(menuProvider != null);
```
