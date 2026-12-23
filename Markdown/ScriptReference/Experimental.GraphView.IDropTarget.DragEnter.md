---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.IDropTarget.DragEnter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.IDropTarget.DragEnter.html"
source_sha256: cdcba480e7dd9413eb87d7fa80b0041a886fb97353a9d687b5b43328a02ac889
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [IDropTarget](Experimental.GraphView.IDropTarget.md).DragEnter

## Declaration

```csharp
public bool DragEnter(UIElements.DragEnterEvent evt,
IEnumerable<ISelectable> selection,
Experimental.GraphView.IDropTarget enteredTarget,
Experimental.GraphView.ISelection dragSource);
```

### Parameters

| Parameter | Description |
| --- | --- |
| evt | The event. |
| selection | The selected elements. |
| enteredTarget | The drop target. |
| dragSource | The drag source. |

### Returns

**bool**
Returns event propagation.

### Description

This method is automatically called when the dragged source intersects the drop target.
