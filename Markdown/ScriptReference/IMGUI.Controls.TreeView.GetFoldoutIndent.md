---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView.GetFoldoutIndent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView.GetFoldoutIndent.html"
source_sha256: 680c77586ec4c0b7242649cee9331215054fa5d699d5c5c32e37066616227268
---

**Method group is Obsolete**

# [TreeView](IMGUI.Controls.TreeView.md).GetFoldoutIndent

## Declaration

```csharp
Obsolete 


protected float GetFoldoutIndent(TreeViewItem item);
```

### Parameters

| Parameter | Description |
| --- | --- |
| item | Item used to determine the indent. |

### Returns

**float**
Indent for the foldout arrow.

### Description

Returns the horizontal foldout offset for an item. This is where the foldout arrow is rendered.

Use this when overriding TreeView.RowGUI to make custom GUI content for the item.  
  
Additional resources: [GetContentIndent](UIElements.TreeView.GetContentIndent.md).
