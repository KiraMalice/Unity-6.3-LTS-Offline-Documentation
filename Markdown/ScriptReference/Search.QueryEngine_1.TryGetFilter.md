---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.QueryEngine_1.TryGetFilter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.QueryEngine_1.TryGetFilter.html"
source_sha256: e34db28111090acb5da04b27a9a6dcc471a097540aa3835f8503f2624edad83b
---

# [QueryEngine<T0>](Search.QueryEngine_1.md).TryGetFilter

## Declaration

```csharp
public bool TryGetFilter(string token,
out Search.IQueryEngineFilter filter);
```

## Declaration

```csharp
public bool TryGetFilter(Regex token,
out Search.IQueryEngineFilter filter);
```

### Parameters

| Parameter | Description |
| --- | --- |
| token | The token used to create the filter. |
| filter | The existing [IQueryEngineFilter](Search.IQueryEngineFilter.md), or null if it does not exist. |

### Returns

**bool**
Returns true if the filter is retrieved or false if the filter does not exist.

### Description

Get a filter by its token.

This method tries to retrieve a filter by its token. If it exists, it will be put in the output parameter "filter" and the function returns true. If the filter does not exist, the parameter "filter" is set to null and the function returns false.

```csharp
// Get the filter corresponding to the token "id"
if (!queryEngine.TryGetFilter("id", out var idFilter))
    Debug.LogError("The filter \"id\" should have been found.");
```

See [GetAllFilters](Search.QueryEngine_1.GetAllFilters.md) for a complete example.
