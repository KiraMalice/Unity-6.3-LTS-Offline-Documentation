---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.ParsedQuery_2.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.ParsedQuery_2.html"
source_sha256: 5e55d20bbf3b391b53096f47299e7d3ae09479e18c3a05e5db4ff5808731f6b8
---

# ParsedQuery<T0,T1>

class in
UnityEditor.Search

## Declaration

```csharp

```

### Description

Provides methods to define an operation that can be used to filter a data set.

<TData>: The filtered data type, <TPayload>: The payload type.

### Properties

| Property | Description |
| --- | --- |
| [errors](Search.ParsedQuery_2-errors.md) | A list of QueryErrors. |
| [evaluationGraph](Search.ParsedQuery_2-evaluationGraph.md) | Query evaluation graph used to evaluate the query. |
| [queryGraph](Search.ParsedQuery_2-queryGraph.md) | Query graph. This graph can be used to walk all the node of the query if you need to do a special type of evaluation. |
| [text](Search.ParsedQuery_2-text.md) | The text that generated the query. |
| [tokens](Search.ParsedQuery_2-tokens.md) | The list of tokens found in the query. |
| [valid](Search.ParsedQuery_2-valid.md) | Indicates if the query is valid or not. |

### Public Methods

| Method | Description |
| --- | --- |
| [Apply](Search.ParsedQuery_2.Apply.md) | Applies the filtering on a payload. |
| [GetNodeAtPosition](Search.ParsedQuery_2.GetNodeAtPosition.md) | Get the query node located at the specified index position in the query. |
| [Optimize](Search.ParsedQuery_2.Optimize.md) | Optimizes the query by optimizing the underlying filtering graph. |
