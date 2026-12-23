---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.QueryEngine_1.SetFilterNestedQueryTransformer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.QueryEngine_1.SetFilterNestedQueryTransformer.html"
source_sha256: f6ab951c76d9853dce85c1be4f85907bd579d46147985dead0ec5b725132e2d7
---

# [QueryEngine<T0>](Search.QueryEngine_1.md).SetFilterNestedQueryTransformer

## Declaration

```csharp
public void SetFilterNestedQueryTransformer(string filterToken,
Func<TNestedQueryData,TRhs> transformer);
```

### Parameters

| Parameter | Description |
| --- | --- |
| filterToken | The identifier of the filter. Typically what precedes the operator in a filter (for example, "id" in "id>=2"). |
| transformer | The transformer function. |

### Description

Sets a filter's nested query transformer function. This function takes the result of a nested query and extracts the necessary data to compare with the filter.

<typeparam name="TNestedQueryData">The type of data returned by the nested query.</typeparam>
<typeparam name="TRhs">The type expected on the right-hand side of the filter.</typeparam>
