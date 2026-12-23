---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Event-pointerType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Event-pointerType.html"
source_sha256: bf832bec9764895e49370500838eed06f5399cc8ed50ff7b7d7fa5da2784c51a
---

# [Event](Event.md).pointerType

## Declaration

```csharp
public PointerType pointerType;
```

### Description

The type of pointer that created this event (for example, mouse, touch screen, pen).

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
