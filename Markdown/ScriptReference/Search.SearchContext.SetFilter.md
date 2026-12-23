---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchContext.SetFilter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchContext.SetFilter.html"
source_sha256: 5420b605ab681bc9bff3fe380f69e0917ef8625a4cfc1d9398bfca55b31e64b0
---

# [SearchContext](Search.SearchContext.md).SetFilter

## Declaration

```csharp
public void SetFilter(string providerId,
bool isEnabled);
```

### Parameters

| Parameter | Description |
| --- | --- |
| providerId | ID of the search provider. See SearchProvider.name.id. |
| isEnabled | If true, enables the search provider to perform a query. |

### Description

Enables or disables a single search provider. A disabled search provider won't be asked to provide items to resolve the query.
