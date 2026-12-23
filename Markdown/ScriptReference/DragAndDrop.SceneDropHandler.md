---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DragAndDrop.SceneDropHandler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DragAndDrop.SceneDropHandler.html"
source_sha256: 25ce44f9797bbbf14500a66a9ed4c51e5a269a4a86f7b156cd2cfcecaa85f378
---

# [DragAndDrop](DragAndDrop.md).SceneDropHandler

## Declaration

```csharp
public delegate DragAndDropVisualMode SceneDropHandler(Object dropUpon,
Vector3 worldPosition,
Vector2 viewportPosition,
Transform parentForDraggedObjects,
bool perform);
```

### Parameters

| Parameter | Description |
| --- | --- |
| dropUpon | Dragged Game Object that is being dropped into the Scene view. |
| worldPosition | Position in the world. |
| viewportPosition | Position in the viewport. |
| parentForDraggedObjects | Parent transform of the dragged object. |
| perform | True if the event is of type EventType.DragPerform. |

### Description

Handler for the Scene.
