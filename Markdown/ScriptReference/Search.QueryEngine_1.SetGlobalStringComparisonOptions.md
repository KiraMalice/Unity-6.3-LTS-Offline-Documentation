---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.QueryEngine_1.SetGlobalStringComparisonOptions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.QueryEngine_1.SetGlobalStringComparisonOptions.html"
source_sha256: 555bbc7260fe3fb5803689129451a3380983c470b990535e9264287f2cbbb2a3
---

# [QueryEngine<T0>](Search.QueryEngine_1.md).SetGlobalStringComparisonOptions

## Declaration

```csharp
public void SetGlobalStringComparisonOptions(stringComparison stringComparison);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stringComparison | String comparison options. |

### Description

Sets global string comparison options. Used for word matching and filter handling (unless overridden by filter).

Calling this function will set the global string comparison options used for word and filter matching:

```csharp
// Set the global string comparison options (default is OrdinalIgnoreCase)
queryEngine.SetGlobalStringComparisonOptions(StringComparison.Ordinal);
```

See [QueryEngine.AddOperatorHandler](Search.QueryEngine_1.AddOperatorHandler.md) for a complete example.
