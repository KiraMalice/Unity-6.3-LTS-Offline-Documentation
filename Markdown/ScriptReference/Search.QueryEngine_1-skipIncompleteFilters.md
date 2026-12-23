---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.QueryEngine_1-skipIncompleteFilters.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.QueryEngine_1-skipIncompleteFilters.html"
source_sha256: bc923069e22e135495b2ea72cc12eb90d9bcba3a3df89d445db2dc66e3af9683
---

# [QueryEngine<T0>](Search.QueryEngine_1.md).skipIncompleteFilters

## Declaration

```csharp
public bool skipIncompleteFilters;
```

### Description

Boolean. Indicates if incomplete filters should be skipped.
If true, filters are skipped. If false and [validateFilters](Search.QueryEngine_1-validateFilters.md) is true, incomplete filters will generate errors when parsed.

See [QueryValidationOptions.skipIncompleteFilters](Search.QueryValidationOptions-skipIncompleteFilters.md) for a complete example.
