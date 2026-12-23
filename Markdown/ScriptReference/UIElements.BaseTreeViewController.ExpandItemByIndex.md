---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BaseTreeViewController.ExpandItemByIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BaseTreeViewController.ExpandItemByIndex.html"
source_sha256: 776cf5a00cd0487a0ad9ffe2aeb3c87237953cd8680fb02dc7f235870ddb9083
---

# [BaseTreeViewController](UIElements.BaseTreeViewController.md).ExpandItemByIndex

## Declaration

```csharp
public void ExpandItemByIndex(int index,
bool expandAllChildren,
bool refresh);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The item index. |
| expandAllChildren | Whether the whole hierarchy under that item will be expanded. |
| refresh | Whether to refresh items or not. Set to false when doing multiple operations on the tree, to only do one RefreshItems once all operations are done. |

### Description

Expands the item with the specified index, making his children visible. Allows to expand the whole hierarchy under that item.
