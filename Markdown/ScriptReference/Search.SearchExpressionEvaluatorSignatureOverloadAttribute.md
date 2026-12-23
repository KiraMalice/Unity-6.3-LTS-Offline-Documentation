---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchExpressionEvaluatorSignatureOverloadAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchExpressionEvaluatorSignatureOverloadAttribute.html"
source_sha256: 40efaece7a4823a7d2e08df4167ffaf1a0076b0d9e0d3e463b7cfefe7ac7a792
---

# SearchExpressionEvaluatorSignatureOverloadAttribute

class in
UnityEditor.Search

## Declaration

```csharp

```

### Description

Allows user to add more function signature overload to a [SearchExpressionEvaluatorAttribute](Search.SearchExpressionEvaluatorAttribute.md).

Here is an evaluator with 2 functional signatures:

```csharp
[Description("Convert arguments to a string allowing you to format the result.")]
[SearchExpressionEvaluator(SearchExpressionType.Selector | SearchExpressionType.Text, SearchExpressionType.Iterable | SearchExpressionType.Literal | SearchExpressionType.Variadic)]
[SearchExpressionEvaluatorSignatureOverload(SearchExpressionType.Iterable | SearchExpressionType.Literal | SearchExpressionType.Variadic)]
public static IEnumerable<SearchItem> FormatItems(SearchExpressionContext c)
{
    var skipCount = 0;
    if (SearchExpression.GetFormatString(c.args[0], out var formatStr))
        skipCount++;
    var items = c.args.Skip(skipCount).SelectMany(e => e.Execute(c));
    var dataSet = SearchExpression.ProcessValues(items, null, item => SearchExpression.FormatItem(c.search, item, formatStr));
    return dataSet;
}
```

### Constructors

| Constructor | Description |
| --- | --- |
| [SearchExpressionEvaluatorSignatureOverloadAttribute](Search.SearchExpressionEvaluatorSignatureOverloadAttribute-ctor.md) | Add an overload signature to an existing SearchExpressionEvaluator. |
