---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchExpression.Check.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchExpression.Check.html"
source_sha256: 20c3f8079ad44bc0e1aa442be831cb25903cf7dd5335261f19e4e8cc60a0a4b7
---

# [SearchExpression](Search.SearchExpression.md).Check

## Declaration

```csharp
public static bool Check(Search.SearchExpression e,
Search.SearchExpressionContext c);
```

### Parameters

| Parameter | Description |
| --- | --- |
| e | SearchExpression to test. |
| c | Execute context of the expression. |

### Returns

**bool**
Returns true if the SearchExpression yields more than one item or if the sole item is true.

### Description

Execute a [SearchExpression](Search.SearchExpression.md) and checks if the internal value of the first yielded [SearchItem](Search.SearchItem.md) is truish. Not 0, not null, not "" and not false.
