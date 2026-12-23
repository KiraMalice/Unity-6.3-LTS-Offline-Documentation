---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.IDropTarget.DragPerform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.IDropTarget.DragPerform.html"
source_sha256: 8947c877c93ce64bd486061aa886d006c370947349d4eb056710d8bb58b2fecb
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [IDropTarget](Experimental.GraphView.IDropTarget.md).DragPerform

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

"This method is automatically called when a drag is performed."
