---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BaseTreeView.ExpandItem.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BaseTreeView.ExpandItem.html"
source_sha256: 2d29d44442e0265e277ceabc2b808fd5eb3e3a43403275f64bcf555e2c99996f
---

# [BaseTreeView](UIElements.BaseTreeView.md).ExpandItem

## Declaration

```csharp
public void ExpandItem(int id,
bool expandAllChildren,
bool refresh);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | The TreeView item identifier. |
| expandAllChildren | When true, all children will also get expanded. This is false by default. |
| refresh | Whether to refresh items or not. Set to false when doing multiple operations on the tree, to only do one RefreshItems once all operations are done. This is true by default. |

### Description

Expands the specified TreeView item.
