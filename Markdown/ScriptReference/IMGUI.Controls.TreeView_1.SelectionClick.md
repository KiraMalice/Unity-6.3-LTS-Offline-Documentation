---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView_1.SelectionClick.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView_1.SelectionClick.html"
source_sha256: 041a569df2dfe34d5ff9e81039dca94f86ce661e9ceeaa246bcdf56efedcac9b
---

# [TreeView<T0>](IMGUI.Controls.TreeView_1.md).SelectionClick

## Declaration

```csharp
protected void SelectionClick(TreeViewItem<TIdentifier> item,
bool keepMultiSelection);
```

### Parameters

| Parameter | Description |
| --- | --- |
| item | TreeViewItem clicked. |
| keepMultiSelection | If true then keeps the multiselection when clicking on a item already part of the selection. If false then clears the selection before selecting the item clicked. For left button clicks this is usually false. For context clicks it is usually true so a context opereration can operate on the multiselection. |

### Description

Use this method in [RowGUI](IMGUI.Controls.TreeView_1.RowGUI.md) to peform the logic of a mouse click.

This method handles multi-selection when using modifier keys together with the mouse click. It is called automatically if the event is not used by the [RowGUI](IMGUI.Controls.TreeView_1.RowGUI.md) method.
