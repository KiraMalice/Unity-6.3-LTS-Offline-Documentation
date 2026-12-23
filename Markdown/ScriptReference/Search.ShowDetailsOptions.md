---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.ShowDetailsOptions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.ShowDetailsOptions.html"
source_sha256: db7ba80015faa42e7611d67932234222d0a0cde0b438bcf2f09c4aecb92d03ce
---

# ShowDetailsOptions

enumeration

## Declaration

```csharp

```

### Description

Defines what details are shown in the preview inspector panel for the search view.

![](../../StaticFiles/ScriptRefImages/Example_ShowDetailsOptions.png).

```csharp
[SearchItemProvider]
internal static SearchProvider CreateProvider()
{
    return new SearchProvider(id, name)
    {
        filterId = "hex:",
        priority = 99999, // put example provider at a low priority
        showDetailsOptions = ShowDetailsOptions.Description | ShowDetailsOptions.Preview,
        fetchItems = (context, items, provider) =>
        {
            var expression = context.searchQuery;
            if (expression.Length == 6 && IsHex(expression))
            {
                expression = "#" + expression;
                items.Add(provider.CreateItem(context, expression, GetColorName(expression),
                    "Look at this " + GetColorName(expression) + " color!",
                    CreateTextureFromColor(expression, 64, 64), null));
            }
            return null;
        },
        fetchPreview = (item, context, size, options) =>
        {
            return CreateTextureFromColor(item.id, (int)size.x, (int)size.y);
        },
    };
}
```

### Properties

| Property | Description |
| --- | --- |
| [None](Search.ShowDetailsOptions.None.md) | No options are defined. |
| [Preview](Search.ShowDetailsOptions.Preview.md) | Show a large preview. |
| [Inspector](Search.ShowDetailsOptions.Inspector.md) | Show an embedded inspector for the selected object. |
| [Actions](Search.ShowDetailsOptions.Actions.md) | Shows selected item possible actions. |
| [Description](Search.ShowDetailsOptions.Description.md) | Show an extended item description. |
| [ListView](Search.ShowDetailsOptions.ListView.md) | Indicates that this search provider wants to display its items in a list view if possible. |
| [DefaultGroup](Search.ShowDetailsOptions.DefaultGroup.md) | Indicates that the provider will always be displayed as a group (tab) even if the result set is empty. |
| [InspectorWithoutHeader](Search.ShowDetailsOptions.InspectorWithoutHeader.md) | Show an embedded inspector for the selected object. Won't show the editor header. |
| [Default](Search.ShowDetailsOptions.Default.md) | Default set of options used when SearchProvider.showDetails is set to true. |
