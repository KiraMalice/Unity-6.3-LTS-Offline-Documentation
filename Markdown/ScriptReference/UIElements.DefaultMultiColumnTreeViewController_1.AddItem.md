---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.DefaultMultiColumnTreeViewController_1.AddItem.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.DefaultMultiColumnTreeViewController_1.AddItem.html"
source_sha256: 1c7b84a86b86651537787d6f2f1372d36fdf9570f69ba035d5516d8d28d56392
---

# [DefaultMultiColumnTreeViewController<T0>](UIElements.DefaultMultiColumnTreeViewController_1.md).AddItem

## Declaration

```csharp
public void AddItem(TreeViewItemData<T> item,
int parentId,
int childIndex,
bool rebuildTree);
```

### Parameters

| Parameter | Description |
| --- | --- |
| item | Item to add. |
| parentId | The parent id for the item. |
| childIndex | The child index in the parent's children list. |
| rebuildTree | Whether to refresh the tree data immediately. If `false`, call [BaseVerticalCollectionView.RefreshItems](UIElements.BaseVerticalCollectionView.RefreshItems.md). |

### Description

Adds an item to the tree.
