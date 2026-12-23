---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DragAndDrop.HierarchyDropHandler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DragAndDrop.HierarchyDropHandler.html"
source_sha256: 4c3fea47add82c9e196e744650facfde8f88c1c102722869847aa1b35079bfb3
---

**Method group is Obsolete**

# [DragAndDrop](DragAndDrop.md).HierarchyDropHandler

## Declaration

```csharp
Obsolete 


public delegate DragAndDropVisualMode HierarchyDropHandler(int dropTargetInstanceID,
HierarchyDropFlags dropMode,
Transform parentForDraggedObjects,
bool perform);
```

### Parameters

| Parameter | Description |
| --- | --- |
| dropTargetInstanceID | ID of the Game Object in the Hierarchy window that is under the mouse cursor. |
| parentForDraggedObjects | The parentForDraggedObjects is only set under special situations in Prefab Mode (most often it will be null). If this value is set the dropTargetInstanceID is 0. And the client code should use 'parentForDraggedObjects' as a forced parent of the drag. |
| perform | True if the event is of type EventType.DragPerform. |
| dropMode | Specify how the dragged object is to be dropped in the Hierarchy window. |

### Returns

**DragAndDropVisualMode**
Returns [DragAndDropVisualMode.None](DragAndDropVisualMode.None.md) if this handler is not able to process event. In that case a new handler will be called for processing. Any other [DragAndDropVisualMode](DragAndDropVisualMode.md) results will stop the handler chain.

### Description

Handler for the Hierarchy.
