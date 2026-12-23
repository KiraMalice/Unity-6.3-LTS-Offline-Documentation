---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.IFilterNode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.IFilterNode.html"
source_sha256: adf66d5ab1113865c44eae464711eeab76313a64c9b96b91ee3e1317ec262b81
---

# IFilterNode

interface in
UnityEditor.Search

  

Implements interfaces:[IQueryNode](Search.IQueryNode.md)

## Declaration

```csharp

```

### Description

Interface representing a filter node.

### Properties

| Property | Description |
| --- | --- |
| [filterId](Search.IFilterNode-filterId.md) | The filter identifier. |
| [filterValue](Search.IFilterNode-filterValue.md) | The filter value. This can be null or empty if the value has not been written yet. |
| [operatorId](Search.IFilterNode-operatorId.md) | The operator identifier. This can be null or empty if the operator has not been written yet. |
| [paramValue](Search.IFilterNode-paramValue.md) | The parameter value. This can be null or empty if the filter is not a filter function, or there is no parameter written yet. |
| [usesParameter](Search.IFilterNode-usesParameter.md) | Indicates if the filter uses a parameter. |
