---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchExpression.Execute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchExpression.Execute.html"
source_sha256: 5be278dc035e405b60e15fc4a36dd57a609292d955d61e1ba2409af57dfedf21
---

# [SearchExpression](Search.SearchExpression.md).Execute(SearchContext,SearchExpressionExecutionFlags)

## Declaration

```csharp

```

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| searchContext | SearchContext used to initialize the SearchExpressionContext that will encapsulate all information relative to expression evaluation. |
| executionFlags | Execution flags helping define how to evaluate the expression. |
| c | SearchExpressionContext that will encapsulate all information relative to expression evaluation. |

### Returns

**void**
Returns an enumerable list of SearchItem.

### Description

Execute a SearchEXpression givent a certain [SearchContext](Search.SearchContext.md) Depending on flags the expression might be valuated in a worker thread (by default) or in the main thread. It returns a an enumerable list of [SearchItem](Search.SearchItem.md).

```csharp
[SearchExpressionEvaluator(SearchExpressionType.Iterable | SearchExpressionType.Variadic)]
[SearchExpressionEvaluatorSignatureOverload(SearchExpressionType.Number, SearchExpressionType.Iterable | SearchExpressionType.Variadic)]
[Description("Extract and returns the X first results for each expression.")]
public static IEnumerable<SearchItem> TakeXFirst(SearchExpressionContext c)
{
    var argIndex = 0;
    var takeNumber = 1;
    if (c.args[0].types.HasFlag(SearchExpressionType.Number))
    {
        ++argIndex;
        takeNumber = Math.Max((int)(c.args[0].GetNumberValue(takeNumber)), 0);
    }

    for ( ; argIndex < c.args.Length; ++argIndex)
    {
        var iterable = c.args[argIndex].Execute(c);
        var taken = 0;
        foreach (var item in iterable)
        {
            if (item == null)
                yield return null;
            else
            {
                yield return item;
                ++taken;
                if (taken == takeNumber)
                {
                    c.Break();
                    break;
                }
            }
        }
    }
}
```
