---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DragAndDrop.PrepareStartDrag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DragAndDrop.PrepareStartDrag.html"
source_sha256: d32e4370d906d0ced12c40b0352420061e424809d04ff508b6eb370c41f46126
---

# [DragAndDrop](DragAndDrop.md).PrepareStartDrag

## Declaration

```csharp
public static void PrepareStartDrag();
```

### Description

Clears drag & drop data.

Clears everything stored in the drag & drop object and prepares it so you can write into it for initiating a drag operation.  
  
Additional resources: [StartDrag](DragAndDrop.StartDrag.md), [paths](DragAndDrop-paths.md), [objectReferences](DragAndDrop-objectReferences.md).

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
