---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BaseTreeViewController.CollapseItemByIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BaseTreeViewController.CollapseItemByIndex.html"
source_sha256: 2e371661ba00940678137b60e913e511a687b6d887791ddb1fc1f453ed184966
---

# [BaseTreeViewController](UIElements.BaseTreeViewController.md).CollapseItemByIndex

## Declaration

```csharp
public void CollapseItemByIndex(int index,
bool collapseAllChildren,
bool refresh);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The item index. |
| collapseAllChildren | Whether the whole hierarchy under that item will be collapsed. |
| refresh | Whether to refresh items or not. Set to false when doing multiple operations on the tree, to only do one RefreshItems once all operations are done. This is true by default. |

### Description

Collapses the item with the specified index, hiding its children. Allows to collapse the whole hierarchy under that item.
