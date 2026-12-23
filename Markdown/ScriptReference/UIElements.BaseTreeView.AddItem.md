---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BaseTreeView.AddItem.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BaseTreeView.AddItem.html"
source_sha256: 0dd9722b087a5a346592a3264cb39c1478a60f5a4b319beb2d6dba06b79ce265
---

# [BaseTreeView](UIElements.BaseTreeView.md).AddItem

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
| rebuildTree | Whether we should call RebuildTree and RefreshItems or not. Set to false when doing multiple additions to save a few rebuilds. |

### Description

Adds an item to the existing tree.
