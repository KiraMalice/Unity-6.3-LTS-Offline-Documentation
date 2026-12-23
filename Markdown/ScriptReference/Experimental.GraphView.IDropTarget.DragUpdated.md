---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.IDropTarget.DragUpdated.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.IDropTarget.DragUpdated.html"
source_sha256: 04169dfb65c08225fbc453ffe8321a9e62cfbbb57ed58fa35b76cfdedc9278c7
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [IDropTarget](Experimental.GraphView.IDropTarget.md).DragUpdated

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

This method is automatically called when the drag source is updated.
