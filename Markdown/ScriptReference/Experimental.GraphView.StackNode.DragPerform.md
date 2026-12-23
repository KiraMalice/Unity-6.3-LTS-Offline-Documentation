---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.StackNode.DragPerform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.StackNode.DragPerform.html"
source_sha256: f9888325ecfc1c7ade1652d4de22e16b279e10aacc92707c78221e6daab43a6f
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [StackNode](Experimental.GraphView.StackNode.md).DragPerform

## Declaration

```csharp
public bool DragPerform(UIElements.DragPerformEvent evt,
IEnumerable<ISelectable> selection,
Experimental.GraphView.IDropTarget dropTarget,
Experimental.GraphView.ISelection dragSource);
```

### Parameters

| Parameter | Description |
| --- | --- |
| evt | The event. |
| selection | The selected elements. |
| dropTarget | The drop target. |
| dragSource | The drag source. |

### Returns

**bool**
Returns event propagation.

### Description

This method is automatically called when a drop event occurs.
