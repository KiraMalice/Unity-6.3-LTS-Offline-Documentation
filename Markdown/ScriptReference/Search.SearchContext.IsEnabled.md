---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchContext.IsEnabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchContext.IsEnabled.html"
source_sha256: 295114dbeadcd2291bd8245c6a77a1e74fc2f6105515f40804b407356df91313
---

# [SearchContext](Search.SearchContext.md).IsEnabled

## Declaration

```csharp
public bool IsEnabled(string providerId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| providerId | ID of the search provider. See SearchProvider.name.id. |

### Returns

**bool**
Returns true if the search provider is enabled for this SearchContext.

### Description

Checks if a search provider is available to process a query.
