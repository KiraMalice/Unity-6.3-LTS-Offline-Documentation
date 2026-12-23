---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchItem.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchItem.html"
source_sha256: b4c0642cd6d1109225232da941cc552ec3792784e961621da3f5a33fa5e729c6
---

# SearchItem

class in
UnityEditor.Search

## Declaration

```csharp

```

### Description

Search items are returned by the search provider to show to the user after a search is performed. The search item holds all the data that is used to sort and present the search results. Some members of a SearchItem can be specified in an asynchronous callback (see SearchItem.fetchThumbnail, SearchItem.fetchDescription, etc).

SearchItems are generally created using the [SearchProvider.CreateItem](Search.SearchProvider.CreateItem.md) function. This example shows how to create a SearchItem with all the members.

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

### Static Properties

| Property | Description |
| --- | --- |
| [clear](Search.SearchItem-clear.md) | A search item representing none, usually used to clear the selection. |

### Properties

| Property | Description |
| --- | --- |
| [context](Search.SearchItem-context.md) | Context used to create that item. |
| [data](Search.SearchItem-data.md) | Search provider defined content. It can be used to transport any data to custom search provider handlers (i.e. `fetchDescription`). |
| [description](Search.SearchItem-description.md) | If no description is provided, SearchProvider.fetchDescription will be called when the item is first displayed. |
| [id](Search.SearchItem-id.md) | Unique ID of the search item for the search provider. |
| [label](Search.SearchItem-label.md) | Display name of the search item. |
| [options](Search.SearchItem-options.md) | Flags that dictate how the search item is displayed and used. |
| [preview](Search.SearchItem-preview.md) | Large preview of the search item. Usually cached by fetchPreview. |
| [provider](Search.SearchItem-provider.md) | Back pointer to the search provider. |
| [score](Search.SearchItem-score.md) | The item relevance score will affect how the item gets sorted by the search provider. Lower scored items have more relevance and are prioritzed. |
| [this[string]](Search.SearchItem.Index_operator.md) | Operator used to get an item field value. |
| [thumbnail](Search.SearchItem-thumbnail.md) | If no thumbnail is provided, SearchProvider.fetchThumbnail is called when the item is first displayed. |
| [value](Search.SearchItem-value.md) | Value set by the search expression system when selecting fields. |

### Constructors

| Constructor | Description |
| --- | --- |
| [SearchItem](Search.SearchItem-ctor.md) | Construct a search item. A search item needs to have at least a unique ID for a given search query. |

### Public Methods

| Method | Description |
| --- | --- |
| [CompareTo](Search.SearchItem.CompareTo.md) | Check if two SearchItems have the same ID. |
| [Equals](Search.SearchItem.Equals.md) | Check if two SearchItems have the same ID. |
| [GetDescription](Search.SearchItem.GetDescription.md) | Fetch and format description. |
| [GetFieldCount](Search.SearchItem.GetFieldCount.md) | Returns the amount of field stored in the search item. |
| [GetFieldNames](Search.SearchItem.GetFieldNames.md) | Returns a list of all field names. |
| [GetFields](Search.SearchItem.GetFields.md) | Enumerate all search items fields. |
| [GetHashCode](Search.SearchItem.GetHashCode.md) | Default Hash of a SearchItem. |
| [GetLabel](Search.SearchItem.GetLabel.md) | Fetch and format label. |
| [GetPreview](Search.SearchItem.GetPreview.md) | Gets the search item preview if available, otherwise the preview is fetched at this time. |
| [GetThumbnail](Search.SearchItem.GetThumbnail.md) | Gets the search item thumbnail if available, otherwise the thumbnail is fetched at this time. The thumbnail is usually used in list view compared to the grid view. |
| [GetValue](Search.SearchItem.GetValue.md) | Get the default search item value of a given field. |
| [RemoveField](Search.SearchItem.RemoveField.md) | Removes an item field. |
| [SetField](Search.SearchItem.SetField.md) | Sets a field value and alias. |
| [ToObject](Search.SearchItem.ToObject.md) | Returns any valid Unity Object held by the search item. |
| [TryGetField](Search.SearchItem.TryGetField.md) | Returns an item field if available. |
| [TryGetValue](Search.SearchItem.TryGetValue.md) | Returns' a field's value if any. Compared to SearchItem.TryGetField this method also resolved built-in field such as id, label, description, value, etc. |
