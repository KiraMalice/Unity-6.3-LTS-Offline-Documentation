---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView_1.SetupDragAndDrop.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView_1.SetupDragAndDrop.html"
source_sha256: 1ace4bff40293d6f2140baee81ae8aa4a0af0d5a90e5213835d3ceb048ca4a0a
---

# [TreeView<T0>](IMGUI.Controls.TreeView_1.md).SetupDragAndDrop

## Declaration

```csharp
protected void SetupDragAndDrop(SetupDragAndDropArgs<TIdentifier> args);
```

### Description

This function is called when [CanStartDrag](IMGUI.Controls.TreeView_1.CanStartDrag.md) returns true.

Override this function to set the global [DragAndDrop](DragAndDrop.md) state and set which items can be dragged and dropped. Use [FindRows](IMGUI.Controls.TreeView_1.FindRows.md) to convert the dragged IDs to TreeViewItems if needed.  
  
You control TreeView drag and drop in the following order:  
1) override [CanStartDrag](IMGUI.Controls.TreeView_1.CanStartDrag.md) to enable dragging TreeViewItems.  
2) override [SetupDragAndDrop](IMGUI.Controls.TreeView_1.SetupDragAndDrop.md) to set which TreeViewItems are dragged.  
3) override [HandleDragAndDrop](IMGUI.Controls.TreeView_1.HandleDragAndDrop.md) to control the drag and drop behavior of the TreeView.  
  
  
Additional resources: [DragAndDrop](DragAndDrop.md).
