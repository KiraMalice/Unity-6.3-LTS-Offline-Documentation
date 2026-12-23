---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView.CanStartDrag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView.CanStartDrag.html"
source_sha256: 0202cf8dc6f7202f0c3d1ee709d6a63572b435f4ed03370cf71fc267e22a4233
---

**Method group is Obsolete**

# [TreeView](IMGUI.Controls.TreeView.md).CanStartDrag

## Declaration

```csharp
Obsolete 


protected bool CanStartDrag(UIElements.CanStartDragArgs args);
```

### Description

This function is called whenever a TreeViewItem is clicked and dragged. It returns false by default.

Override this function so it returns true to enable drag and drop behavior for TreeViewItems.  
  
You control TreeView drag and drop in the following order:  
1) override [CanStartDrag](UIElements.TreeView.CanStartDrag.md) to enable dragging TreeViewItems.  
2) override [SetupDragAndDrop](UIElements.TreeView.SetupDragAndDrop.md) to set which TreeViewItems are dragged.  
3) override [HandleDragAndDrop](UIElements.TreeView.HandleDragAndDrop.md) to control the drag and drop behavior of the TreeView.
