---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BaseTreeViewController.Move.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BaseTreeViewController.Move.html"
source_sha256: 8fd3077211cb1d59f12570aa9e1a9218e691600b39f03b84cc08a0afa065460e
---

# [BaseTreeViewController](UIElements.BaseTreeViewController.md).Move

## Declaration

```csharp
public void Move(int id,
int newParentId,
int childIndex,
bool rebuildTree);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | The ID of the item to move. |
| newParentId | The new parent ID. -1 if moved at the root. |
| childIndex | The child index to insert at under the parent. -1 will add as the last child. |
| rebuildTree | Whether we need to rebuild tree data. Set to false when doing multiple operations. |

### Description

Moves an item by ID, to a new parent and child index.
