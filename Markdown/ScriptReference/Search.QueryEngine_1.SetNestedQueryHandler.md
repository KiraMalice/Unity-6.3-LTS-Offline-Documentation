---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.QueryEngine_1.SetNestedQueryHandler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.QueryEngine_1.SetNestedQueryHandler.html"
source_sha256: 41c3cc22f1afb4b087f21b53a7fbf0978893d4a287c173b3afa9da68e71c2f45
---

# [QueryEngine<T0>](Search.QueryEngine_1.md).SetNestedQueryHandler

## Declaration

```csharp
public void SetNestedQueryHandler(Func<string,string,IEnumerable<TNestedQueryData>> handler);
```

### Parameters

| Parameter | Description |
| --- | --- |
| handler | The function that handles nested queries. It receives the nested query and the filter token on which the query is applied, and returns an IEnumerable. |

### Description

Sets the function that will handle nested queries. Only one handler can be set.

<typeparam name="TNestedQueryData">The type of data returned by the nested query.</typeparam>
