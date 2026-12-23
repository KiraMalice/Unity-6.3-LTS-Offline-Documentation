---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchExpressionRuntime.Push.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchExpressionRuntime.Push.html"
source_sha256: 5d17e80e035ed8bbeba9c5c17dfa5362ff52e7fd9733e523180c3a4fc225dfa4
---

# [SearchExpressionRuntime](Search.SearchExpressionRuntime.md).Push

## Declaration

```csharp
public IDisposable Push(Search.SearchExpression searchExpression,
IEnumerable<SearchExpression> args);
```

## Declaration

```csharp
public IDisposable Push(Search.SearchItem item);
```

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| searchExpression | Expression to evaluate. |
| args | Parameters passed to the expression to evaluate. |
| flags | Exeution Flags used to add to the flags specified in the expression being evaluated. |
| item | Push a new yielded item in the current evaluation frame. |

### Returns

**IDisposable**
Returns a new disposable Scope. When out this scope is disposed the newly created SearchExpressionContext will be removed from the frames.

### Description

Push a new [SearchExpression](Search.SearchExpression.md) with its arguments to be evaluated. This is useful if a user defined evaluator needs to generate a new Context of evaluation.
