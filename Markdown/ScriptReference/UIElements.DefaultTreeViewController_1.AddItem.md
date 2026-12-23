---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.DefaultTreeViewController_1.AddItem.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.DefaultTreeViewController_1.AddItem.html"
source_sha256: c4d6339865301541fd98dad3cdda2bd47483a6a507fa4d6444061d68759ecb17
---

# [DefaultTreeViewController<T0>](UIElements.DefaultTreeViewController_1.md).AddItem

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
