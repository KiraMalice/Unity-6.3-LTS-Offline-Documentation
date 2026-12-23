---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView_1.IsChildListForACollapsedParent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView_1.IsChildListForACollapsedParent.html"
source_sha256: ed8fcb4fc6bc4dadaceaa786b966dbc19cb99da05e5306cc46890f01a9367947
---

# [TreeView<T0>](IMGUI.Controls.TreeView_1.md).IsChildListForACollapsedParent

## Declaration

```csharp
protected static bool IsChildListForACollapsedParent(IList<TreeViewItem<TIdentifier>> childList);
```

### Parameters

| Parameter | Description |
| --- | --- |
| childList | Children list of a TreeViewItem. |

### Description

Utility method for checking if the `childList` is identical to the one returned by the [CreateChildListForCollapsedParent](IMGUI.Controls.TreeView_1.CreateChildListForCollapsedParent.md) method.
