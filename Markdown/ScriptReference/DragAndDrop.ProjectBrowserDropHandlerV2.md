---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DragAndDrop.ProjectBrowserDropHandlerV2.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DragAndDrop.ProjectBrowserDropHandlerV2.html"
source_sha256: 3fd37e89a2c4ecc11857e3b5daf3a42280f609db72b15b24f46ac97cbd4c25ec
---

# [DragAndDrop](DragAndDrop.md).ProjectBrowserDropHandlerV2

## Declaration

```csharp
public delegate DragAndDropVisualMode ProjectBrowserDropHandlerV2(EntityId dragEntityId,
string dropUponPath,
bool perform);
```

### Parameters

| Parameter | Description |
| --- | --- |
| dragEntityId | ID of the dragged asset that is dropped into the Project browser window. |
| dropUponPath | Path of the dragged asset that is dropped into the Project browser window. |
| perform | True if the event is of type EventType.DragPerform. |

### Returns

**DragAndDropVisualMode**
Returns [DragAndDropVisualMode.None](DragAndDropVisualMode.None.md) if this handler is not able to process the event. In that case a new handler will be called for processing. Any other [DragAndDropVisualMode](DragAndDropVisualMode.md) results will stop the handler chain.

### Description

Handler for the Project.
