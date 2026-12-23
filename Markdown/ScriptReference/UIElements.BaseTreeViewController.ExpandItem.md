---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BaseTreeViewController.ExpandItem.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BaseTreeViewController.ExpandItem.html"
source_sha256: d0fe866ece9b809507f60f0791d8e68095016361399298ce376c34d1122471e8
---

# [BaseTreeViewController](UIElements.BaseTreeViewController.md).ExpandItem

## Declaration

```csharp
public void ExpandItem(int id,
bool expandAllChildren,
bool refresh);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | The item ID. |
| expandAllChildren | Whether the whole hierarchy under that item will be expanded. |
| refresh | Whether to refresh items or not. Set to false when doing multiple operations on the tree, to only do one RefreshItems once all operations are done. This is true by default. |

### Description

Expands the item with the specified ID, making its children visible. Allows to expand the whole hierarchy under that item.
