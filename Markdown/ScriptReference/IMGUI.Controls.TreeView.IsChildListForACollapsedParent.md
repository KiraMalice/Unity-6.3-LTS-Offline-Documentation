---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView.IsChildListForACollapsedParent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView.IsChildListForACollapsedParent.html"
source_sha256: e6520862b863dd61794fcc5f8e134424c7c4230249e728ae606c3856cf369819
---

**Method group is Obsolete**

# [TreeView](IMGUI.Controls.TreeView.md).IsChildListForACollapsedParent

## Declaration

```csharp
Obsolete 


protected static bool IsChildListForACollapsedParent(IList<TreeViewItem> childList);
```

### Parameters

| Parameter | Description |
| --- | --- |
| childList | Children list of a TreeViewItem. |

### Description

Utility method for checking if the `childList` is identical to the one returned by the [CreateChildListForCollapsedParent](UIElements.TreeView.CreateChildListForCollapsedParent.md) method.
