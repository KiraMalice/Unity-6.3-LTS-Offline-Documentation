---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView_1.HandleDragAndDrop.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView_1.HandleDragAndDrop.html"
source_sha256: ccbf7a46ae319c7543ca8b2ff521f3979197376bc977bf6df382df8645db67cc
---

# [TreeView<T0>](IMGUI.Controls.TreeView_1.md).HandleDragAndDrop

## Declaration

```csharp
protected DragAndDropVisualMode HandleDragAndDrop(DragAndDropArgs<TIdentifier> args);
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
1) override [CanStartDrag](IMGUI.Controls.TreeView_1.CanStartDrag.md) to enable dragging TreeViewItems.  
2) override [SetupDragAndDrop](IMGUI.Controls.TreeView_1.SetupDragAndDrop.md) to set which TreeViewItems are dragged.  
3) override [HandleDragAndDrop](IMGUI.Controls.TreeView_1.HandleDragAndDrop.md) to control the drag and drop behavior of the TreeView.
