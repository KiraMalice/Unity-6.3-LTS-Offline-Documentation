---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchExpression.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchExpression.html"
source_sha256: 5ebfbc6d0b7d5ee72cd3eb0d9fe1cf88d1f7480247efb8533fa15af9dae5b593
---

# SearchExpression

class in
UnityEditor.Search

## Declaration

```csharp

```

### Description

Search expressions allow you to add to the search query language to express complex queries that cross-reference multiple providers, for example, to search for all objects in a scene that use a shader that doesn’t compile.  
  
Search expressions can be chained together to transform or perform set manipulations on Search Items.  
  
The manual contains example on [How to use Search Expression](https://docs.unity3d.com/Documentation/Manual/search-expressions.html) .

These examples show how SearchExpression are used in an evaluator:

```csharp
using System;
using System.Collections;
using System.Collections.Generic;
using System.ComponentModel;
using System.Linq;
using UnityEditor;
using UnityEditor.Search;
using UnityEngine;

public class SearchExpressionEvaluator_Example
{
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


    [MenuItem("Examples/ExpressionEvaluator/Take First")]
    static void TestTakeFirst()
    {
        var ctx = SearchService.CreateContext("takexfirst{[1,2,3,4], [34, 45, 66], t:script}");
        SearchService.ShowWindow(ctx);
    }

    [MenuItem("Examples/ExpressionEvaluator/Take 2 First")]
    static void TestTake2First()
    {
        var ctx = SearchService.CreateContext("takexfirst{2, [1,2,3,4], [34, 45, 66], t:script}");
        SearchService.ShowWindow(ctx);
    }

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

    [MenuItem("Examples/ExpressionEvaluator/Selection ids")]
    static void SelectionIds()
    {
        var ctx = SearchService.CreateContext("selectionids{}");
        SearchService.ShowWindow(ctx);
    }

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

    [MenuItem("Examples/ExpressionEvaluator/Selection ids to Paths")]
    static void IdsToPaths()
    {
        var ctx = SearchService.CreateContext("IdsToPaths{selectionids{}}");
        SearchService.ShowWindow(ctx);
    }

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

    [MenuItem("Examples/ExpressionEvaluator/Get Script Paths")]
    static void GetScriptPaths()
    {
        var ctx = SearchService.CreateContext("formatitems{t:script search}");
        SearchService.ShowWindow(ctx);
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [alias](Search.SearchExpression-alias.md) | Alias name of an expression. This is useful to assign a more readable results to methematic expression (lile Count). |
| [innerText](Search.SearchExpression-innerText.md) | This is the inner text of the expression. This means the text without any special delimiters. Ex: the expression [1, 2, 3] which is a set expression would have an innerText of 1,2,3. |
| [name](Search.SearchExpression-name.md) | The name of the evaluator function or hte outer text. This is mostly a debuggin field. |
| [outerText](Search.SearchExpression-outerText.md) | This is the outer text of the expression. This means the full text with any special delimiters. Ex: the expression [1, 2, 3] which is a set expression would have an outerText of [1,2,3]. |
| [parameters](Search.SearchExpression-parameters.md) | The parameter list of the expression. Note that each parameter is an expression in itself. |
| [types](Search.SearchExpression-types.md) | Aggrregate types of the expression. This is mostly used to validate parameters of an expression. |

### Public Methods

| Method | Description |
| --- | --- |
| [Execute](Search.SearchExpression.Execute.md) | Execute a SearchEXpression givent a certain SearchContext Depending on flags the expression might be valuated in a worker thread (by default) or in the main thread. It returns a an enumerable list of SearchItem. |
| [GetBooleanValue](Search.SearchExpression.GetBooleanValue.md) | Try to parse the innerText and convert it to a boolean value. |
| [GetNumberValue](Search.SearchExpression.GetNumberValue.md) | Try to parse the innerText and convert it to a double value. |
| [IsKeyword](Search.SearchExpression.IsKeyword.md) | Check if the innerText of an expression is a builtin SearchExpressionKeyword. |
| [ToString](Search.SearchExpression.ToString.md) | Convert an expression to a string representation. |

### Static Methods

| Method | Description |
| --- | --- |
| [Check](Search.SearchExpression.Check.md) | Execute a SearchExpression and checks if the internal value of the first yielded SearchItem is truish. Not 0, not null, not "" and not false. |
| [CreateId](Search.SearchExpression.CreateId.md) | Generate a unique id. This is useful when creating new SearchItem. |
| [CreateItem](Search.SearchExpression.CreateItem.md) | Create a new SearchItem from a value with an optional label. |
| [FormatItem](Search.SearchExpression.FormatItem.md) | Take a format string and replace all selectors in it with the selected values obtained from a SearchItem. |
| [GetFormatString](Search.SearchExpression.GetFormatString.md) | Extract a format string from a given expression. This function should be used to extract a format string from an input parameter of a SearchExpression. For example: the evaluator print{"this is it: @label"} takes a format string as its first parameter. |
| [IsTrue](Search.SearchExpression.IsTrue.md) | Check if the internal value of a SearchItem is truish. It means the value is not 0, not null, not "" and not false. |
| [ProcessValues](Search.SearchExpression.ProcessValues.md) | Take a group of SearchItems and apply a processHandler transformer function to the item in order to sets its internal value or an outputValueField. Note that these items are processed in the main thread thus allowing you to resolve any kind of selectors. |
| [TryConvertToDouble](Search.SearchExpression.TryConvertToDouble.md) | Resolve a selector on an item and try to convert the selected value to a double. |
