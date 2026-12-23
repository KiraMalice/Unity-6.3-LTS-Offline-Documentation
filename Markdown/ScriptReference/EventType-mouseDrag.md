---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EventType-mouseDrag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EventType-mouseDrag.html"
source_sha256: 9ee784752977729113058159c0cc63235320ba0810431c9f57e432545f44df44
---

**Removed**

# [EventType](EventType.md).mouseDrag

## Declaration

```csharp
Obsolete
```

### Description

An event that is called when the mouse is clicked and dragged.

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
