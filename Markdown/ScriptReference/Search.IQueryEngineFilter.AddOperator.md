---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.IQueryEngineFilter.AddOperator.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.IQueryEngineFilter.AddOperator.html"
source_sha256: 350e01159d9468ea609e28890985e1fb0208b5fa84109b6f5800cd8e90be39da
---

# [IQueryEngineFilter](Search.IQueryEngineFilter.md).AddOperator

## Declaration

```csharp
public Search.QueryFilterOperator AddOperator(string op);
```

### Parameters

| Parameter | Description |
| --- | --- |
| op | The operator identifier. |

### Returns

**QueryFilterOperator**
The added, or existing, [QueryFilterOperator](Search.QueryFilterOperator.md).

### Description

Add a custom filter operator specific to the filter.

Custom operators defined on a filter take precedence over operators defined globally on the [QueryEngine](Search.QueryEngine_1.md). This is useful if you wish to have a custom operator only for a specific filter, or if you wish to override the default behavior of a built-in operator for a specific filter. If the operator already exists, the existing operator is returned.

```csharp
// Override global operators with specific operator handlers for this filter
filter.AddOperator("=").AddHandler((Vector2 ev, Vector2 fv) => ev == fv);
filter.AddOperator("!=").AddHandler((Vector2 ev, Vector2 fv) => ev != fv);
```

See [IQueryEngineFilter](Search.IQueryEngineFilter.md) for a complete example.
