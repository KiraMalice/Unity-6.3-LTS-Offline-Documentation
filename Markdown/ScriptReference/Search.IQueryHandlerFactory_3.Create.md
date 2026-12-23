---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.IQueryHandlerFactory_3.Create.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.IQueryHandlerFactory_3.Create.html"
source_sha256: f207c0f1779dbbb3c5709d9d140dab929bde30da7fd89661a14ab0c1791862f1
---

# [IQueryHandlerFactory<T0,T1,T2>](Search.IQueryHandlerFactory_3.md).Create

## Declaration

```csharp
public TQueryHandler Create(Search.QueryGraph graph,
ICollection<QueryError> errors);
```

### Parameters

| Parameter | Description |
| --- | --- |
| graph | A graph representing a query. |
| errors | A collection of errors. Use this to report errors when needed. |

### Returns

**TQueryHandler**
An IQueryHandler.

### Description

Implement this function to create a new query handler for a specific query graph.
