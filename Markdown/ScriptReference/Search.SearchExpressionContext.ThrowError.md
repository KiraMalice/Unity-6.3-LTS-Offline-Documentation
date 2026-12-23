---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchExpressionContext.ThrowError.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchExpressionContext.ThrowError.html"
source_sha256: 527da1d41e7ff410b56ecc8cad2b6b00664d14f787745be2c43c50fa9f9b3f96
---

# [SearchExpressionContext](Search.SearchExpressionContext.md).ThrowError

## Declaration

```csharp
public void ThrowError(string message);
```

## Declaration

```csharp
public void ThrowError(string message,
stringView errorPosition);
```

### Description

Stop a [SearchExpression](Search.SearchExpression.md) evaluation by throwing a SearchExceptionEvaluatorException. User writing an evaluator can decide to throw thse exceptions if the parameters passed to evaluation are not valid or if a problem happens during evaluation.
