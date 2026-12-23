---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.ItemSelectors.GetItemContentStyle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.ItemSelectors.GetItemContentStyle.html"
source_sha256: 98fca647eec416576b55d45252ecf793b2518cd0ffd484f633130115b02a6c99
---

# [ItemSelectors](Search.ItemSelectors.md).GetItemContentStyle

## Declaration

```csharp
public static GUIStyle GetItemContentStyle(Search.SearchColumn column);
```

### Parameters

| Parameter | Description |
| --- | --- |
| column | Search column drawing the item. |

### Returns

**GUIStyle**
GUI style to render the item.

### Description

Returns the default item GUI style used to draw the cell of a search item property in table view.

The GUI style will draw the item aligned either left, middle or right based on the search column settings.
