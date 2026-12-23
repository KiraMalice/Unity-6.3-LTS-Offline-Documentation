---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchExpressionRuntime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchExpressionRuntime.html"
source_sha256: c64bfdf13cf18144c1b45899baeed65b18b384ca67e1a30aaa92b097dce45fcb
---

# SearchExpressionRuntime

struct in
UnityEditor.Search

## Declaration

```csharp

```

### Description

Encapsulate all the runtime data needed to evaluate a root expression and all its parameters. This class contains the [SearchContext](Search.SearchContext.md) that created the root [SearchExpression](Search.SearchExpression.md) and all the stack frames needed to evaluate all the nested [SearchExpression](Search.SearchExpression.md).

### Properties

| Property | Description |
| --- | --- |
| [current](Search.SearchExpressionRuntime-current.md) | Current SearchExpressionContext corresponding to the stack frame being evaluated. |
| [frames](Search.SearchExpressionRuntime-frames.md) | The stack of all SearchExpressionContext being evaluated. |
| [items](Search.SearchExpressionRuntime-items.md) | The stack of SearchItems that have been yielded by each execution frame. |
| [search](Search.SearchExpressionRuntime-search.md) | Initial SearchContext contaning the text that was used to parse the initial root SearchExpression. |
| [valid](Search.SearchExpressionRuntime-valid.md) | Is the current runtime valid. This means are there any SearchExpressionContext being evaluated. |

### Public Methods

| Method | Description |
| --- | --- |
| [Push](Search.SearchExpressionRuntime.Push.md) | Push a new SearchExpression with its arguments to be evaluated. This is useful if a user defined evaluator needs to generate a new Context of evaluation. |
| [ToString](Search.SearchExpressionRuntime.ToString.md) | Get a string representation of the current SearchExpressionRuntime. |
