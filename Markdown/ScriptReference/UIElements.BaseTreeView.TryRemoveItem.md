---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BaseTreeView.TryRemoveItem.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BaseTreeView.TryRemoveItem.html"
source_sha256: d277152ac14862cffe430194612bddee85052b72ccfac954b5cbea90a31f3f4e
---

# [BaseTreeView](UIElements.BaseTreeView.md).TryRemoveItem

## Declaration

```csharp
public bool TryRemoveItem(int id,
bool rebuildTree);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | The item id. |
| rebuildTree | Whether we need to rebuild tree data. Set to false when doing multiple additions to save a few rebuilds. |

### Returns

**bool**
If the item was removed from the tree.

### Description

Removes an item of the tree if it can find it.
