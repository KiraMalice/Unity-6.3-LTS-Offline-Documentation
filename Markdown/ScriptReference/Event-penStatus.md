---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Event-penStatus.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Event-penStatus.html"
source_sha256: 5cdbd720efb35034b048578a2ebfbefa2776951ae4c3d56b88e4b1bd97bdef6b
---

# [Event](Event.md).penStatus

## Declaration

```csharp
public PenStatus penStatus;
```

### Description

Specifies the state of the pen. For example, whether the pen is in contact with the screen or tablet, whether the pen is inverted, and whether buttons are pressed.

On macOS, penStatus will not reflect changes to button mappings.  
  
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
            {
                if (m_Event.penStatus == PenStatus.Contact)
                    Debug.Log("Pen is in contact with screen or tablet.");
            }
        else
            Debug.Log("Mouse Down.");                   //If it's not a pen event, it's a mouse event. 
        }
    }
}
```
