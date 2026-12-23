---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EventType-mouseUp.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EventType-mouseUp.html"
source_sha256: dddede52b6b0211a3dd17bdc685a14a31db2762cf2ab6adb336ecbc7bf2184a4
---

**Removed**

# [EventType](EventType.md).mouseUp

## Declaration

```csharp
Obsolete
```

### Description

An event that is called when the mouse is no longer being clicked.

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
