---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView.GetContentIndent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView.GetContentIndent.html"
source_sha256: eaf58a975930a45ed32b42a9823b755727040fb86890c6b3b7648efd69389fc3
---

**Method group is Obsolete**

# [TreeView](IMGUI.Controls.TreeView.md).GetContentIndent

## Declaration

```csharp
Obsolete 


protected float GetContentIndent(TreeViewItem item);
```

### Parameters

| Parameter | Description |
| --- | --- |
| item | Item used to determine the indent. |

### Returns

**float**
Indent.

### Description

Returns the horizontal content offset for an item. This is where the content should begin (after the foldout arrow).

Use this when overriding TreeView.RowGUI to make custom GUI content for the item.  
  
Additional resources: [GetFoldoutIndent](UIElements.TreeView.GetFoldoutIndent.md).
