---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.IDropTarget.DragLeave.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.IDropTarget.DragLeave.html"
source_sha256: c8bc830f32ffcc7c2187db31161a2295457dd7898dcc7b35c5005893b81812e4
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [IDropTarget](Experimental.GraphView.IDropTarget.md).DragLeave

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

This method is automatically called when the dragged source no longer intersects the drop target.
