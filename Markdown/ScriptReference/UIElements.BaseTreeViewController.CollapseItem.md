---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BaseTreeViewController.CollapseItem.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BaseTreeViewController.CollapseItem.html"
source_sha256: 1276a432d922c159685f8dac4fe8ee1a8d1452b83efcf7e529dafaa2aea320a8
---

# [BaseTreeViewController](UIElements.BaseTreeViewController.md).CollapseItem

## Declaration

```csharp
public void CollapseItem(int id,
bool collapseAllChildren,
bool refresh);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | The item ID. |
| collapseAllChildren | Whether the whole hierarchy under that item will be collapsed. |
| refresh | Whether to refresh items or not. Set to false when doing multiple operations on the tree, to only do one RefreshItems once all operations are done. |

### Description

Collapses the item with the specified ID, hiding its children. Allows to collapse the whole hierarchy under that item.
