---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.IQueryEngineFilter.SetNestedQueryTransformer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.IQueryEngineFilter.SetNestedQueryTransformer.html"
source_sha256: b4b8620941e106d2aa16b78fc8d97cd7bf19ef4a2ac2e03cfa1a3d36617303f3
---

# [IQueryEngineFilter](Search.IQueryEngineFilter.md).SetNestedQueryTransformer

## Declaration

```csharp
public void SetNestedQueryTransformer(Func<TNestedQueryData,TRhs> transformer);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transformer | The transformer function. |

### Description

Sets the filter's nested query transformer function. This function takes the result of a nested query and extracts the necessary data to compare with the filter.
