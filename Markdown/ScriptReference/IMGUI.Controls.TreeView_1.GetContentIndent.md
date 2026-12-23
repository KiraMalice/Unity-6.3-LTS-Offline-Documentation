---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView_1.GetContentIndent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView_1.GetContentIndent.html"
source_sha256: e6b4de12eed61fcc7b2cb9eeff1bc8baf0bd63a28af572e50c698976d15d6b46
---

# [TreeView<T0>](IMGUI.Controls.TreeView_1.md).GetContentIndent

## Declaration

```csharp
protected float GetContentIndent(TreeViewItem<TIdentifier> item);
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

Use this when overriding [TreeView<T0>.RowGUI](IMGUI.Controls.TreeView_1.RowGUI.md) to make custom GUI content for the item.  
  
Additional resources: [GetFoldoutIndent](IMGUI.Controls.TreeView_1.GetFoldoutIndent.md).
