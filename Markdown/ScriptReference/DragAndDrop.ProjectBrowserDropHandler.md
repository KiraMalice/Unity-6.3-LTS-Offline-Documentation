---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DragAndDrop.ProjectBrowserDropHandler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DragAndDrop.ProjectBrowserDropHandler.html"
source_sha256: bd2d5c2b96492aac839381cf9f908f6dc379075ca0f06ec5502857de967b1934
---

**Method group is Obsolete**

# [DragAndDrop](DragAndDrop.md).ProjectBrowserDropHandler

## Declaration

```csharp
Obsolete 


public delegate DragAndDropVisualMode ProjectBrowserDropHandler(int dragInstanceID,
string dropUponPath,
bool perform);
```

### Parameters

| Parameter | Description |
| --- | --- |
| dragInstanceId | ID of the dragged asset that is dropped into the Project browser window. |
| dropUponPath | Path of the dragged asset that is dropped into the Project browser window. |
| perform | True if the event is of type EventType.DragPerform. |

### Returns

**DragAndDropVisualMode**
Returns [DragAndDropVisualMode.None](DragAndDropVisualMode.None.md) if this handler is not able to process the event. In that case a new handler will be called for processing. Any other [DragAndDropVisualMode](DragAndDropVisualMode.md) results will stop the handler chain.

### Description

Handler for the Project.
