---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView_1.GetFoldoutIndent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView_1.GetFoldoutIndent.html"
source_sha256: 296d78e51f94318d375edb708290e405040e6e51c7833b3d6aefb9ae8697aa1d
---

# [TreeView<T0>](IMGUI.Controls.TreeView_1.md).GetFoldoutIndent

## Declaration

```csharp
protected float GetFoldoutIndent(TreeViewItem<TIdentifier> item);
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

Use this when overriding [TreeView<T0>.RowGUI](IMGUI.Controls.TreeView_1.RowGUI.md) to make custom GUI content for the item.  
  
Additional resources: [GetContentIndent](IMGUI.Controls.TreeView_1.GetContentIndent.md).
