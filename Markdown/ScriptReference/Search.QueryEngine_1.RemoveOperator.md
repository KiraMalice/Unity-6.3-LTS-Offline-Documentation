---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.QueryEngine_1.RemoveOperator.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.QueryEngine_1.RemoveOperator.html"
source_sha256: 5fc080bb8a9678bbd2aaa299fad5a6900f987d5252b7fb7a73192a1c9f814140
---

# [QueryEngine<T0>](Search.QueryEngine_1.md).RemoveOperator

## Declaration

```csharp
public void RemoveOperator(string op);
```

### Parameters

| Parameter | Description |
| --- | --- |
| op | The operator identifier. |

### Description

Removes a custom operator that was added on the [QueryEngine](Search.QueryEngine_1.md).

```csharp
// Remove an operator based on its token
var operatorToken = "%";
queryEngine.RemoveOperator(operatorToken);
```
