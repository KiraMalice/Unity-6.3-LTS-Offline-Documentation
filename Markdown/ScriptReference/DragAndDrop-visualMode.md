---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DragAndDrop-visualMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DragAndDrop-visualMode.html"
source_sha256: 3f64bfc44f5f7367e608b28d180b25c7c7d31245f8e3c40ea215cf9e8ccecbeb
---

# [DragAndDrop](DragAndDrop.md).visualMode

## Declaration

```csharp
public static DragAndDropVisualMode visualMode;
```

### Description

The visual indication of the drag.

Default is [DragAndDropVisualMode.Link](DragAndDropVisualMode.Link.md).

```csharp
using UnityEngine;
using UnityEditor;

public class Example : MonoBehaviour
{
    void OnGUI()
    {
        EventType eventType = Event.current.type;
        if (eventType == EventType.DragUpdated ||
            eventType == EventType.DragPerform)
        {
            // Show a copy icon on the drag
            DragAndDrop.visualMode = DragAndDropVisualMode.Copy;

            if (eventType == EventType.DragPerform)
            {
                DragAndDrop.AcceptDrag();
            }
            Event.current.Use();
        }
    }
}
```
