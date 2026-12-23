---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchExpression.IsKeyword.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchExpression.IsKeyword.html"
source_sha256: 6f53edd4c31235f07fdd2acdc29fb1e4fb04f3a79cdd9306be8c0b17e70ebe6e
---

# [SearchExpression](Search.SearchExpression.md).IsKeyword

## Declaration

```csharp
public bool IsKeyword(Search.SearchExpressionKeyword keyword);
```

### Parameters

| Parameter | Description |
| --- | --- |
| keyword | Builtin keyword to check the expression against. |

### Returns

**bool**
Returns if the expression is a builtin Search Expression keyword.

### Description

Check if the innerText of an expression is a builtin [SearchExpressionKeyword](Search.SearchExpressionKeyword.md).
