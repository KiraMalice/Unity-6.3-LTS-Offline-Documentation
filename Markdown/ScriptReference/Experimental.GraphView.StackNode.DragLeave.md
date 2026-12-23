---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.StackNode.DragLeave.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.StackNode.DragLeave.html"
source_sha256: cb7432a5616693f835f1606f14d6c8e0a6d7414e49a7859f62524a0c161d1ceb
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [StackNode](Experimental.GraphView.StackNode.md).DragLeave

## Declaration

```csharp
public bool DragLeave(UIElements.DragLeaveEvent evt,
IEnumerable<ISelectable> selection,
Experimental.GraphView.IDropTarget leftTarget,
Experimental.GraphView.ISelection dragSource);
```

### Parameters

| Parameter | Description |
| --- | --- |
| evt | The event. |
| selection | The selected elements. |
| leftTarget | The drop target. |
| dragSource | The drag source. |

### Returns

**bool**
Returns event propagation.

### Description

This method is automatically called when a drag leave event occurs.
