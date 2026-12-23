---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.QueryEngine_1.AddNestedQueryAggregator.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.QueryEngine_1.AddNestedQueryAggregator.html"
source_sha256: 6ccc9776210d966f69d0f4e752b5f45bc2648ea1f1d3b104781eaafd330c8051
---

# [QueryEngine<T0>](Search.QueryEngine_1.md).AddNestedQueryAggregator

## Declaration

```csharp
public void AddNestedQueryAggregator(string token,
Func<IEnumerable<TNestedQueryData>,IEnumerable<TNestedQueryData>> aggregator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| token | Name of the aggregator used when typing the query. This name is converted to lowercase when parsing the query to speed up the process. |
| aggregator | Aggregator function. Takes the results of the nested query, and returns an aggregate that contains any number of items. |

### Description

Adds a new nested query aggregator. An aggregator is an operation that can be applied on a nested query to aggregate the results of the nested query according to certain criteria.

<typeparam name="TNestedQueryData">The type of data returned by the nested query.</typeparam>
