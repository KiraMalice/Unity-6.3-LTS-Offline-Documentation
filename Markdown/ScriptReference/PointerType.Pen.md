---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PointerType.Pen.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PointerType.Pen.html"
source_sha256: 4be746c7aa2b6b507989cae8cbb01637ddf1adf25e4fabf3daf6c5ca0e3d8268
---

# [PointerType](PointerType.md).Pen

## Declaration

```csharp

```

### Description

The pointer type for pen events.

Before you process an event as a pen event, you should check the [PointerType](PointerType.md) of a mouse event (e.g. [EventType.MouseDown](EventType.MouseDown.md)).
When a user uses a pen, some mouse events are often mixed with pen events in the event stream, and you can't distinguish them by type because mouse and pen events share the same [EventType](EventType.md). Instead, use [PointerType](PointerType.md) to distinguish them. Otherwise, Unity processes all incoming mouse events as pen events, which can lead to unexpected behavior because the mouse events (pointerType = Mouse) do not have pen event fields, like [PenStatus](PenStatus.md), set.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void OnGUI()
    {
        Event m_Event = Event.current;

        if (m_Event.type == EventType.MouseDown)
        {
            if (m_Event.pointerType == PointerType.Pen)     //Check if it's a pen event.
                Debug.Log("Pen Down.");
            else 
                Debug.Log("Mouse Down.");                   //If it's not a pen event, it's a mouse event. 
        }
    }
}
```
