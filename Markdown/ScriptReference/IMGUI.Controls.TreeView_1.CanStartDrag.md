---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView_1.CanStartDrag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView_1.CanStartDrag.html"
source_sha256: bbfc342213285411a454a881897923ac3f1e6ca27922ad1038d609aa1ba02c31
---

# [TreeView<T0>](IMGUI.Controls.TreeView_1.md).CanStartDrag

## Declaration

```csharp
protected bool CanStartDrag(CanStartDragArgs<TIdentifier> args);
```

### Description

This function is called whenever a TreeViewItem is clicked and dragged. It returns false by default.

Override this function so it returns true to enable drag and drop behavior for TreeViewItems.  
  
You control TreeView drag and drop in the following order:  
1) override [CanStartDrag](IMGUI.Controls.TreeView_1.CanStartDrag.md) to enable dragging TreeViewItems.  
2) override [SetupDragAndDrop](IMGUI.Controls.TreeView_1.SetupDragAndDrop.md) to set which TreeViewItems are dragged.  
3) override [HandleDragAndDrop](IMGUI.Controls.TreeView_1.HandleDragAndDrop.md) to control the drag and drop behavior of the TreeView.
