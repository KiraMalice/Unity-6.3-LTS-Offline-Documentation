---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchExpression.CreateItem.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchExpression.CreateItem.html"
source_sha256: 90fd41da428a85f294b7f792a0d316967aca55ae4db7e6b58f0bef134fee5bcc
---

# [SearchExpression](Search.SearchExpression.md).CreateItem

## Declaration

```csharp
public static Search.SearchItem CreateItem(string label,
object value,
string description);
```

## Declaration

```csharp
public static Search.SearchItem CreateItem(string value,
string label);
```

## Declaration

```csharp
public static Search.SearchItem CreateItem(double value,
string label);
```

## Declaration

```csharp
public static Search.SearchItem CreateItem(int value,
string label);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | Optional label of the SearchItem. This will be displayed in the search Window. |
| value | Initial value of the SearchItem. |
| description | Optional description of the SearchItem. This will be displayed in the search Window. |

### Returns

**SearchItem**
Returns a new SearchItem.

### Description

Create a new [SearchItem](Search.SearchItem.md) from a value with an optional label.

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
