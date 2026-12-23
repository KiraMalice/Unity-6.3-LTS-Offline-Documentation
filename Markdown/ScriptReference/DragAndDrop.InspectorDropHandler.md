---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DragAndDrop.InspectorDropHandler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DragAndDrop.InspectorDropHandler.html"
source_sha256: b1a3944342a23fc2117f99a2f616df1a9d47482fe95ddf88c8212039844f06ae
---

# [DragAndDrop](DragAndDrop.md).InspectorDropHandler

## Declaration

```csharp
public delegate DragAndDropVisualMode InspectorDropHandler(Object[] targets,
bool perform);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targets | Target objects of the drag operation. |
| perform | True if the event is of type [EventType.DragPerform](EventType.DragPerform.md). |

### Returns

**DragAndDropVisualMode**
Returns [DragAndDropVisualMode.None](DragAndDropVisualMode.None.md) if this handler is not able to process the event. In that case a new handler will be called for processing. Any other [DragAndDropVisualMode](DragAndDropVisualMode.md) results will stop the handler chain.

### Description

Handler for the Inspector.
