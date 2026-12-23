---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView.SelectionClick.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView.SelectionClick.html"
source_sha256: ee7db2db56f6b7ab482d9f065c5feea38f60acbe9533fdf46d337009c972e121
---

**Method group is Obsolete**

# [TreeView](IMGUI.Controls.TreeView.md).SelectionClick

## Declaration

```csharp
Obsolete 


protected void SelectionClick(TreeViewItem item,
bool keepMultiSelection);
```

### Parameters

| Parameter | Description |
| --- | --- |
| item | TreeViewItem clicked. |
| keepMultiSelection | If true then keeps the multiselection when clicking on a item already part of the selection. If false then clears the selection before selecting the item clicked. For left button clicks this is usually false. For context clicks it is usually true so a context opereration can operate on the multiselection. |

### Description

Use this method in [RowGUI](UIElements.TreeView.RowGUI.md) to peform the logic of a mouse click.

This method handles multi-selection when using modifier keys together with the mouse click. It is called automatically if the event is not used by the [RowGUI](UIElements.TreeView.RowGUI.md) method.
