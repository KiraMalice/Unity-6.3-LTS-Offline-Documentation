---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchExpression.FormatItem.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchExpression.FormatItem.html"
source_sha256: 582f5c1a0328fdad807f5a40114076f07f9f8667efc32695c924c5216d43065d
---

# [SearchExpression](Search.SearchExpression.md).FormatItem

## Declaration

```csharp
public static string FormatItem(Search.SearchContext ctx,
Search.SearchItem item,
string formatString);
```

### Parameters

| Parameter | Description |
| --- | --- |
| ctx | SearchContext that yielded the SearchItem. |
| item | SearchItem to select value from. |
| formatString | Format string that mayh contain selectors. |

### Returns

**string**
Returns a string where selectors have been replaced by the selected values from a given SearchItem.

### Description

Take a format string and replace all selectors in it with the selected values obtained from a [SearchItem](Search.SearchItem.md).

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
