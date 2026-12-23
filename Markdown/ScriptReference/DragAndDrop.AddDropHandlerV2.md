---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DragAndDrop.AddDropHandlerV2.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DragAndDrop.AddDropHandlerV2.html"
source_sha256: cea001733ea03eaca8f93a39d5dbc406c69ba5a11243dea0580451cff44401f3
---

#

### Parameters

| Parameter | Description |
| --- | --- |
| handler | Function to handle drop on the corresponding window. |

### Description

Allow override of the default behavior for the corresponding window. Multiple handlers can be registered on the same window. If a handler returns [DragAndDropVisualMode.None](DragAndDropVisualMode.None.md) the system will check the next handler. Any other results ([DragAndDropVisualMode.Rejected](DragAndDropVisualMode.Rejected.md) or others [DragAndDropVisualMode](DragAndDropVisualMode.md)) means this handler has processed the drop event and no other handler will be called. The last handler is the default Unity handler.

```csharp
using UnityEditor;
using UnityEngine;
using System;

static class DragDropSample
{
    static DragAndDropVisualMode ProjectHandler(EntityId id, string path, bool perform)
    {
        if (perform)
            Debug.Log($"Dropped upon {path} {id}");
        else
            Debug.Log($"Dragging upon {path} {id}");
        return DragAndDropVisualMode.Move;
    }

    public static void AddDragProjectHandler()
    {
        // Add the handler
        DragAndDrop.AddDropHandlerV2(ProjectHandler);
    }

    public static void RemoveProjectHandler()
    {
        // Remove the handler
        DragAndDrop.RemoveDropHandlerV2(ProjectHandler);
    }
}
```
