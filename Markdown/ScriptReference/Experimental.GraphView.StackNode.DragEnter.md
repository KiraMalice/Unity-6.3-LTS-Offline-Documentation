---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.StackNode.DragEnter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.StackNode.DragEnter.html"
source_sha256: 2c43fe7fe6261e4ecd4a05ebb2f815ef7e5a8a28d565152c30d9ff9475f75190
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [StackNode](Experimental.GraphView.StackNode.md).DragEnter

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

This method is automatically called when a drag leave event occurs.
