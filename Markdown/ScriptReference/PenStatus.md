---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PenStatus.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PenStatus.html"
source_sha256: 4623533eef305b095b5c7f3ce959585b4ae79ec67139ee84a76e2f3a14efec53
---

# PenStatus

enumeration

## Declaration

```csharp

```

### Description

Options for specifying the state of the pen. For example, whether the pen is in contact with the screen or tablet, whether the pen is inverted, and whether buttons are pressed. You can combine states using bitwise OR operators.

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
                if (m_Event.penStatus == PenStatus.None)
                    Debug.Log("Pen is in a neutral state.");
                else if (m_Event.penStatus == PenStatus.Inverted)
                    Debug.Log("The pen is inverted.");
                else if (m_Event.penStatus == PenStatus.Barrel)
                    Debug.Log("Barrel button on pen is down.");
                else if (m_Event.penStatus == PenStatus.Contact)
                    Debug.Log("Pen is in contact with screen or tablet.");
                else if (m_Event.penStatus == PenStatus.Eraser)
                    Debug.Log("Pen is in erase mode.");
            }
        else
            Debug.Log("Mouse Down.");                   //If it's not a pen event, it's a mouse event. 
        }
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [None](PenStatus.None.md) | The pen is in a neutral state. |
| [Contact](PenStatus.Contact.md) | The pen is in contact with the screen or tablet. |
| [Barrel](PenStatus.Barrel.md) | The barrel button on the pen is currently pressed. |
| [Inverted](PenStatus.Inverted.md) | The pen is inverted. |
| [Eraser](PenStatus.Eraser.md) | The pen is in erase mode. |
