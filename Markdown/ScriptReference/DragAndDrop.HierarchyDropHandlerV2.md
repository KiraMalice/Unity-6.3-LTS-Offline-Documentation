---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DragAndDrop.HierarchyDropHandlerV2.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DragAndDrop.HierarchyDropHandlerV2.html"
source_sha256: d77c00259ef33470755185e9fae860a7f572f2e7a164cf2b62a3edf8dd2015fc
---

# [DragAndDrop](DragAndDrop.md).HierarchyDropHandlerV2

## Declaration

```csharp
public delegate DragAndDropVisualMode HierarchyDropHandlerV2(EntityId dropTargetEntityId,
HierarchyDropFlags dropMode,
Transform parentForDraggedObjects,
bool perform);
```

### Parameters

| Parameter | Description |
| --- | --- |
| dropTargetEntityId | ID of the Game Object in the Hierarchy window that is under the mouse cursor. |
| parentForDraggedObjects | The parentForDraggedObjects is only set under special situations in Prefab Mode (most often it will be null). If this value is set the dropTargetEntityId is 0. And the client code should use 'parentForDraggedObjects' as a forced parent of the drag. |
| perform | True if the event is of type EventType.DragPerform. |
| dropMode | Specify how the dragged object is to be dropped in the Hierarchy window. |

### Returns

**DragAndDropVisualMode**
Returns [DragAndDropVisualMode.None](DragAndDropVisualMode.None.md) if this handler is not able to process event. In that case a new handler will be called for processing. Any other [DragAndDropVisualMode](DragAndDropVisualMode.md) results will stop the handler chain.

### Description

Handler for the Hierarchy.
