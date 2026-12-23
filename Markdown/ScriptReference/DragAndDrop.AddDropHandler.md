---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DragAndDrop.AddDropHandler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DragAndDrop.AddDropHandler.html"
source_sha256: cd4c368bcea3de20bf0a9048ad3b21a1b8561562e9d2d0cdec50fa5b690385f0
---

**Method group is Obsolete**

# [DragAndDrop](DragAndDrop.md).AddDropHandler

## Declaration

```csharp
Obsolete 


public static void AddDropHandler(ProjectBrowserDropHandler handler);
```

## Declaration

```csharp
Obsolete 


public static void AddDropHandler(DragAndDrop.SceneDropHandler handler);
```

## Declaration

```csharp
Obsolete 


public static void AddDropHandler(HierarchyDropHandler handler);
```

## Declaration

```csharp
Obsolete 


public static void AddDropHandler(DragAndDrop.InspectorDropHandler handler);
```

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
    static DragAndDropVisualMode ProjectHandler(int id, string path, bool perform)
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
        DragAndDrop.AddDropHandler(ProjectHandler);
    }

    public static void RemoveProjectHandler()
    {
        // Remove the handler
        DragAndDrop.RemoveDropHandler(ProjectHandler);
    }
}
```
