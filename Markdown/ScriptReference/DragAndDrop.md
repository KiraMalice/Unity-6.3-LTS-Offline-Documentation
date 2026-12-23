---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DragAndDrop.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DragAndDrop.html"
source_sha256: aa93cf656e920ff2da668f197d6953aa006f4ebca5e062d1d7073fc80b972e7a
---

# DragAndDrop

class in
UnityEditor

## Declaration

```csharp

```

### Description

Editor drag & drop operations.

### Static Properties

| Property | Description |
| --- | --- |
| [activeControlID](DragAndDrop-activeControlID.md) | Get or set ID of currently active drag and drop control. |
| [entityIds](DragAndDrop-entityIds.md) | References to Entity Ids being dragged. |
| [objectReferences](DragAndDrop-objectReferences.md) | References to objects being dragged. |
| [paths](DragAndDrop-paths.md) | The file names being dragged. |
| [visualMode](DragAndDrop-visualMode.md) | The visual indication of the drag. |

### Static Methods

| Method | Description |
| --- | --- |
| [AcceptDrag](DragAndDrop.AcceptDrag.md) | Accept a drag operation. |
| [AddDropHandlerV2](DragAndDrop.AddDropHandlerV2.md) | Allow override of the default behavior for the corresponding window. Multiple handlers can be registered on the same window. If a handler returns DragAndDropVisualMode.None the system will check the next handler. Any other results (DragAndDropVisualMode.Rejected or others DragAndDropVisualMode) means this handler has processed the drop event and no other handler will be called. The last handler is the default Unity handler. |
| [GetGenericData](DragAndDrop.GetGenericData.md) | Get data associated with current drag and drop operation. |
| [HasHandler](DragAndDrop.HasHandler.md) | Check if the handler is already registered for the destination window ID. |
| [PrepareStartDrag](DragAndDrop.PrepareStartDrag.md) | Clears drag & drop data. |
| [RemoveDropHandlerV2](DragAndDrop.RemoveDropHandlerV2.md) | Unregister a specific Drop Handler from a Window Drop Target. |
| [SetGenericData](DragAndDrop.SetGenericData.md) | Set data associated with current drag and drop operation. |
| [StartDrag](DragAndDrop.StartDrag.md) | Start a drag operation. |

### Delegates

| Delegate | Description |
| --- | --- |
| [HierarchyDropHandlerV2](DragAndDrop.HierarchyDropHandlerV2.md) | Handler for the Hierarchy. |
| [InspectorDropHandler](DragAndDrop.InspectorDropHandler.md) | Handler for the Inspector. |
| [ProjectBrowserDropHandlerV2](DragAndDrop.ProjectBrowserDropHandlerV2.md) | Handler for the Project. |
| [SceneDropHandler](DragAndDrop.SceneDropHandler.md) | Handler for the Scene. |
