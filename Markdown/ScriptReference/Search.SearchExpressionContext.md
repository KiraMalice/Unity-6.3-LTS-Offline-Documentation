---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchExpressionContext.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchExpressionContext.html"
source_sha256: 4e7e9a86bdedb1edb83cd62c04db1e19a3fd96036e6e807c9797860e9c9fbeef
---

# SearchExpressionContext

struct in
UnityEditor.Search

## Declaration

```csharp

```

### Description

This context encapsulate all the datas needed to evaluate a [SearchExpression](Search.SearchExpression.md) and it allows user to interact with the evaluation runtime of an expression. A SearchExpressionContext is created automatically with a [SearchExpressionRuntime](Search.SearchExpressionRuntime.md) anytime [SearchExpression.Execute](Search.SearchExpression.Execute.md) is called.

Here is an example showing ow the SearchExpressionContext is used during evaluation:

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

### Properties

| Property | Description |
| --- | --- |
| [args](Search.SearchExpressionContext-args.md) | Arguments of passed to the SearchExpression being evaluated. |
| [expression](Search.SearchExpressionContext-expression.md) | [[]SearchExpression] being evaluated. |
| [items](Search.SearchExpressionContext-items.md) | SearchItems yielded by the evaluation of a searchExpression. |
| [runtime](Search.SearchExpressionContext-runtime.md) | SearchExpressionRuntime associated with this context. The runtime stores all runtime data (stack frames, stack of contex and items) necessary for evaluation of a SearchExpression. |
| [search](Search.SearchExpressionContext-search.md) | SearchContex containing the search query that was parsed to create the SearchExpression. |
| [valid](Search.SearchExpressionContext-valid.md) | Is the current context valid or not. If invalid it means the associated SearchExpression is null or the SearchExiressionRuntime is invalid. |

### Public Methods

| Method | Description |
| --- | --- |
| [Break](Search.SearchExpressionContext.Break.md) | Break the evaluation of a SearchExpression meaning items won't be yielded anymore. |
| [Continue](Search.SearchExpressionContext.Continue.md) | Tell SearchExpression evaluation to continue. |
| [IsBreaking](Search.SearchExpressionContext.IsBreaking.md) | Has the current context being flagged to break execution? |
| [IsContinuing](Search.SearchExpressionContext.IsContinuing.md) | Has the current context being flagged to continue execution? |
| [ResetIterationControl](Search.SearchExpressionContext.ResetIterationControl.md) | Restart evaluation and iteration of SearchExpression. |
| [ResolveAlias](Search.SearchExpressionContext.ResolveAlias.md) | Try to resolve an alias value using the SearchExpressionRuntime attached to this context. Each frame if asked to resolve a SearchExpression.alias. |
| [ThrowError](Search.SearchExpressionContext.ThrowError.md) | Stop a SearchExpression evaluation by throwing a SearchExceptionEvaluatorException. User writing an evaluator can decide to throw thse exceptions if the parameters passed to evaluation are not valid or if a problem happens during evaluation. |
| [ToString](Search.SearchExpressionContext.ToString.md) | Get string representation of a context. |
