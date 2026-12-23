---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.QueryEngine_1-skipUnknownFilters.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.QueryEngine_1-skipUnknownFilters.html"
source_sha256: a6e0fd170f54077c1dffec68faf871e5ab26d3e40b5b7196d38e5222f3fa0c9c
---

# [QueryEngine<T0>](Search.QueryEngine_1.md).skipUnknownFilters

## Declaration

```csharp
public bool skipUnknownFilters;
```

### Description

Boolean. Indicates if unknown filters should be skipped.
If true, unknown filters are skipped. If false and [validateFilters](Search.QueryEngine_1-validateFilters.md) is true, unknown filters will generate errors if no default filter handler is provided.

See [QueryValidationOptions.skipUnknownFilters](Search.QueryValidationOptions-skipUnknownFilters.md) for a complete example.
