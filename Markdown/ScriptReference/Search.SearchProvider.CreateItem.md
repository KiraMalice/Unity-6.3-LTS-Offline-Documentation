---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchProvider.CreateItem.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchProvider.CreateItem.html"
source_sha256: e554a42cafa86d0a851b0d0e3a44c1044a6ed9e9017710e1da7a0d928a42f6ac
---

# [SearchProvider](Search.SearchProvider.md).CreateItem

## Declaration

```csharp
public Search.SearchItem CreateItem(Search.SearchContext context,
string id,
int score,
string label,
string description,
Texture2D thumbnail,
object data);
```

## Declaration

```csharp
Obsolete 


public Search.SearchItem CreateItem(string id,
int score,
string label,
string description,
Texture2D thumbnail,
object data);
```

## Declaration

```csharp
public Search.SearchItem CreateItem(Search.SearchContext context,
string id);
```

## Declaration

```csharp
Obsolete 


public Search.SearchItem CreateItem(string id);
```

## Declaration

```csharp
Obsolete 


public Search.SearchItem CreateItem(string id,
string label);
```

## Declaration

```csharp
public Search.SearchItem CreateItem(string id,
string label,
string description,
Texture2D thumbnail,
object data);
```

## Declaration

```csharp
public Search.SearchItem CreateItem(Search.SearchContext context,
string id,
string label,
string description,
Texture2D thumbnail,
object data);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | Search context from the query that generates this item. |
| id | Unique ID of the search item. This is used to remove duplicates in the user view. |
| score | Relevance score of the search item. The relevance score is used to sort all the results per search provider. Lower relevance scores indicate more relevance and are shown first. |
| label | Display name of the item. It is displayed on the first line of the search item UI widget. If there is no `label` given, the `id` parameter is used instead. |
| description | The search item description is displayed on the second line of the search item UI widget. |
| thumbnail | The search item thumbnail is displayed to the left of the item label and description as a preview. |
| data | Search provider defined content. It can be used to transport any data to custom search provider handlers (i.e. [SearchProvider.fetchDescription](Search.SearchProvider-fetchDescription.md)). |

### Returns

**SearchItem**
The newly created search item attached to the current search provider.

### Description

Helper function to create a new search item for the current search provider.

For different use cases see [SearchProvider](Search.SearchProvider.md), [SearchProvider.id](Search.SearchProvider-id.md), [SearchProvider.isExplicitProvider](Search.SearchProvider-isExplicitProvider.md), [SearchProvider.priority](Search.SearchProvider-priority.md).
