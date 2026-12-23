---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BaseTreeView.SetRootItems.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BaseTreeView.SetRootItems.html"
source_sha256: 24f62655b1ed83a576ba99572646f0d529626db2f408d536962485ebfa4356f2
---

# [BaseTreeView](UIElements.BaseTreeView.md).SetRootItems

## Declaration

```csharp
public void SetRootItems(IList<TreeViewItemData<T>> rootItems);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rootItems | The TreeView root items. |

### Description

Sets the root items to use with the default tree view controller.

Root items can include their children directly.
This will force the use of a DefaultTreeViewController\_1.
