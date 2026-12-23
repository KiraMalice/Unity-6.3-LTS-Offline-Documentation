---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BaseTreeViewController.TryRemoveItem.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BaseTreeViewController.TryRemoveItem.html"
source_sha256: 6185bc7eeb6159ecd3bc4dcb8b5cade20a8418273cfd7d06e026eaf0c0e55348
---

# [BaseTreeViewController](UIElements.BaseTreeViewController.md).TryRemoveItem

## Declaration

```csharp
public bool TryRemoveItem(int id,
bool rebuildTree);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | The item id. |
| rebuildTree | Whether to refresh the tree data. Set to `false` when doing multiple operations and call [BaseVerticalCollectionView.RefreshItems](UIElements.BaseVerticalCollectionView.RefreshItems.md). |

### Returns

**bool**
Whether the item was successfully found and removed.

### Description

Removes an item by id.
