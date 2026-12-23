---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView.HandleDragAndDrop.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView.HandleDragAndDrop.html"
source_sha256: 4d0184e50179ec9e30b6d5d0ffe06a06f8277eabd187776a46488c873e9f9177
---

**Method group is Obsolete**

# [TreeView](IMGUI.Controls.TreeView.md).HandleDragAndDrop

## Declaration

```csharp
Obsolete 


protected DragAndDropVisualMode HandleDragAndDrop(DragAndDropArgs args);
```

### Parameters

| Parameter | Description |
| --- | --- |
| args | Drag and drop arguments. |

### Description

Override this function to control the drag and drop behavior of the TreeView.

This function is called continously when a drag and drop operation is active and the cursor is over the TreeView. Note that the drag and drop operation can have been initiated outside the TreeView.  
  
Use the state in [DragAndDrop](DragAndDrop.md) to determine the objects for the drag and drop. This function returns a [DragAndDropVisualMode](DragAndDropVisualMode.md) value that controls the cursor state.  
  
You control TreeView drag and drop in the following order:  
1) override [CanStartDrag](UIElements.TreeView.CanStartDrag.md) to enable dragging TreeViewItems.  
2) override [SetupDragAndDrop](UIElements.TreeView.SetupDragAndDrop.md) to set which TreeViewItems are dragged.  
3) override [HandleDragAndDrop](UIElements.TreeView.HandleDragAndDrop.md) to control the drag and drop behavior of the TreeView.
