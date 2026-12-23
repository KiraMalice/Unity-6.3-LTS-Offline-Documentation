---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchExpressionContext.ResolveAlias.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchExpressionContext.ResolveAlias.html"
source_sha256: 4a0d465f34d7a3751278b5698683918f149a1425a806fc1b55e692e49f169b48
---

# [SearchExpressionContext](Search.SearchExpressionContext.md).ResolveAlias

## Declaration

```csharp
public string ResolveAlias(string defaultLabel);
```

## Declaration

```csharp
public string ResolveAlias(Search.SearchExpression expr,
string defaultLabel);
```

### Parameters

| Parameter | Description |
| --- | --- |
| defaultLabel | If no exeuction frames are present this becomes the default alias to be resolved. |
| expr | Default expression to look to resolve the alias. If null, use the runtime to resolve the alias. |

### Returns

**string**
Returns a resolved alias.

### Description

Try to resolve an alias value using the [SearchExpressionRuntime](Search.SearchExpressionRuntime.md) attached to this context. Each frame if asked to resolve a [SearchExpression.alias](Search.SearchExpression-alias.md).

```csharp
[Description("Returns ids of current selection")]
[SearchExpressionEvaluator(SearchExpressionEvaluationHints.ThreadNotSupported)]
public static IEnumerable<SearchItem> SelectionIds(SearchExpressionContext c)
{
    var instanceIds = UnityEditor.Selection.instanceIDs;
    foreach (var id in instanceIds)
    {
        yield return SearchExpression.CreateItem(id, c.ResolveAlias("selected id"));
    }
}
```
