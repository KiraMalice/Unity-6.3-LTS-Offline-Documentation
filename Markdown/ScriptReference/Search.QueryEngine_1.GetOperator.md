---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.QueryEngine_1.GetOperator.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.QueryEngine_1.GetOperator.html"
source_sha256: 083569f476b65a0b52fd0ea87265845d4f6d518f3b1dcc50aa5e409d40dc4118
---

# [QueryEngine<T0>](Search.QueryEngine_1.md).GetOperator

## Declaration

```csharp
public Search.QueryFilterOperator GetOperator(string op);
```

### Parameters

| Parameter | Description |
| --- | --- |
| op | The operator identifier. |

### Returns

**QueryFilterOperator**
The global [QueryFilterOperator](Search.QueryFilterOperator.md).

### Description

Get a custom operator added on the [QueryEngine](Search.QueryEngine_1.md).

This method returns a [QueryFilterOperator](Search.QueryFilterOperator.md) that was added on the [QueryEngine](Search.QueryEngine_1.md). If the operator does not exist, the [QueryFilterOperator](Search.QueryFilterOperator.md) will be invalid (see [QueryFilterOperator.valid](Search.QueryFilterOperator-valid.md)).

```csharp
// Get an operator based on its token and add some handlers on it.
var operatorToken = "%";
var operatorObject = queryEngine.GetOperator(operatorToken);
if (operatorObject.valid)
    operatorObject.AddHandler((float ev, float fv) => Math.Abs(ev % fv) < 0.0000001f);
```

See [AddOperator](Search.QueryEngine_1.AddOperator.md) for a complete example.
