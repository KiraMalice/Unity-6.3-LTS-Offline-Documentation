---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchExpression.TryConvertToDouble.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchExpression.TryConvertToDouble.html"
source_sha256: baea442c0cdaeba3db17f6f6de5142e56f9b43472707925ed44c8987995c2818
---

# [SearchExpression](Search.SearchExpression.md).TryConvertToDouble

## Declaration

```csharp
public static bool TryConvertToDouble(Search.SearchItem item,
out double value,
string selector);
```

### Parameters

| Parameter | Description |
| --- | --- |
| item | SearchItem to extract the value from. |
| value | Resulting value. |
| selector | Selector use to access an item value. If null, we will use the internal item value. |

### Returns

**bool**
Returns true if we were able to select the value and convert it to a double.

### Description

Resolve a selector on an item and try to convert the selected value to a double.

```csharp
[Description("Returns asset paths corresponding to a list of instance ids")]
[SearchExpressionEvaluator("IdsToPaths", SearchExpressionEvaluationHints.ThreadNotSupported, SearchExpressionType.Iterable)]
public static IEnumerable<SearchItem> IdsToPath(SearchExpressionContext c)
{
    foreach (var idItem in c.args[0].Execute(c))
    {
        if (SearchExpression.TryConvertToDouble(idItem, out var idNum))
        {
            var id = (int)idNum;
            var path = AssetDatabase.GetAssetPath(id);
            if (!string.IsNullOrEmpty(path))
            {
                yield return SearchExpression.CreateItem(path, c.ResolveAlias("asset path"));
            }
        }
    }
}
```
