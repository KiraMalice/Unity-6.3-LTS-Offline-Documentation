---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DragAndDrop.StartDrag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DragAndDrop.StartDrag.html"
source_sha256: 217c56f7e31c098f2c96a4803705a264142081e152dc37aed5e0f3bf1c98e872
---

# [DragAndDrop](DragAndDrop.md).StartDrag

## Declaration

```csharp
public static void StartDrag(string title);
```

### Description

Start a drag operation.

Initiates a drag operation with the current drag object state. Use [paths](DragAndDrop-paths.md) and/or [objectReferences](DragAndDrop-objectReferences.md) to setup
drag state.  
  
Additional resources: [PrepareStartDrag](DragAndDrop.PrepareStartDrag.md), [paths](DragAndDrop-paths.md), [objectReferences](DragAndDrop-objectReferences.md).

```csharp
using UnityEngine;
using UnityEditor;

public class Example : MonoBehaviour
{
    void OnGUI()
    {
        if (Event.current.type == EventType.MouseDrag)
        {
            // Clear out drag data
            DragAndDrop.PrepareStartDrag();

            // Set up what we want to drag
            DragAndDrop.paths = new string[] { "/Users/joe/myPath.txt" };

            // Start the actual drag
            DragAndDrop.StartDrag("Dragging title");

            // Make sure no one uses the event after us
            Event.current.Use();
        }
    }
}
```
