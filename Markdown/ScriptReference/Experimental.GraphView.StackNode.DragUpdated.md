---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.StackNode.DragUpdated.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.StackNode.DragUpdated.html"
source_sha256: 6dd89474948f1f7de93c87f04e737c50a52fe4e5b5e9333fe3c846789993da16
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [StackNode](Experimental.GraphView.StackNode.md).DragUpdated

## Declaration

```csharp
public bool DragUpdated(UIElements.DragUpdatedEvent evt,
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

This method is automatically called when a drag updated event occurs.
