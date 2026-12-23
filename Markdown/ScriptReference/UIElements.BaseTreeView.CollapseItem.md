---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BaseTreeView.CollapseItem.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BaseTreeView.CollapseItem.html"
source_sha256: 45114fa8334a3468c1aca2e1451d371d7ed9e07e5907e5d7f67c41c43ffdffd6
---

# [BaseTreeView](UIElements.BaseTreeView.md).CollapseItem

## Declaration

```csharp
public void CollapseItem(int id,
bool collapseAllChildren,
bool refresh);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | The TreeView item identifier. |
| collapseAllChildren | When true, all children will also get collapsed. This is false by default. |
| refresh | Whether to refresh items or not. Set to false when doing multiple operations on the tree, to only do one RefreshItems once all operations are done. This is true by default. |

### Description

Collapses the specified TreeView item.
