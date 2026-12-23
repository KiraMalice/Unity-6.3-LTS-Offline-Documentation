---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchExpression.GetFormatString.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchExpression.GetFormatString.html"
source_sha256: af4a06c5a81dad9e9428bb77c18ff94b01f1d36c693247b5b5941c54d6034774
---

# [SearchExpression](Search.SearchExpression.md).GetFormatString

## Declaration

```csharp
public static bool GetFormatString(Search.SearchExpression expr,
out string formatStr);
```

### Parameters

| Parameter | Description |
| --- | --- |
| expr | Expression to convert to a format string. |
| formatStr | Extracted format string. |

### Returns

**bool**
Returns true if the SearchExpression was succesfully converted to a format string.

### Description

Extract a format string from a given expression. This function should be used to extract a format string from an input parameter of a SearchExpression. For example: the evaluator print{"this is it: @label"} takes a format string as its first parameter.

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
