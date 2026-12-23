---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EventType-mouseDown.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EventType-mouseDown.html"
source_sha256: 4a2a8512cd6964f1f551774a71343d95215e102b8fbb310089b7a64a7e1eaf6f
---

**Removed**

# [EventType](EventType.md).mouseDown

## Declaration

```csharp
Obsolete
```

### Description

An event that is called when the mouse is clicked.

```csharp
//Attach this script to a GameObject
//This script is a basic overview of some of the Event Types available. It outputs messages depending on the current Event Type.

using UnityEngine;

public class Example : MonoBehaviour
{
    void OnGUI()
    {
        Event m_Event = Event.current;

        if (m_Event.type == EventType.MouseDown)
        {
            Debug.Log("Mouse Down.");
        }

        if (m_Event.type == EventType.MouseDrag)
        {
            Debug.Log("Mouse Dragged.");
        }

        if (m_Event.type == EventType.MouseUp)
        {
            Debug.Log("Mouse Up.");
        }
    }
}
```
