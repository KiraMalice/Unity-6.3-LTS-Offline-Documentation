---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EventType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EventType.html"
source_sha256: ef0fffdd033ec1881b5e0f1e63519356e7cde12d67927f472bb2a4229850f704
---

# EventType

enumeration

## Declaration

```csharp

```

### Description

Types of UnityGUI input and processing events.

Use this to tell which type of event has taken place in the GUI. Types of Events include mouse clicking, mouse dragging, button pressing, the mouse entering or exiting the window, and the scroll wheel as well as others mentioned below.  
  
Events can be used to prevent other GUI elements from responding to that event. Refer to [Event.Use](Event.Use.md).  
  
Additional resources: [Event.type](Event-type.md), [Event](Event.md), [GUI Scripting Guide](../Manual/GUIScriptingGuide.md).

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

### Properties

| Property | Description |
| --- | --- |
| [MouseDown](EventType.MouseDown.md) | Mouse button was pressed. |
| [MouseUp](EventType.MouseUp.md) | Mouse button was released. |
| [MouseMove](EventType.MouseMove.md) | Mouse was moved (Editor views only). |
| [MouseDrag](EventType.MouseDrag.md) | Mouse was dragged. |
| [KeyDown](EventType.KeyDown.md) | A keyboard key was pressed. |
| [KeyUp](EventType.KeyUp.md) | A keyboard key was released. |
| [ScrollWheel](EventType.ScrollWheel.md) | The scroll wheel was moved. |
| [Repaint](EventType.Repaint.md) | A repaint event. One is sent every frame. |
| [Layout](EventType.Layout.md) | A layout event. |
| [DragUpdated](EventType.DragUpdated.md) | Editor only: drag & drop operation updated. |
| [DragPerform](EventType.DragPerform.md) | Editor only: drag & drop operation performed. |
| [DragExited](EventType.DragExited.md) | Editor only: drag & drop operation exited. |
| [Ignore](EventType.Ignore.md) | Event should be ignored. |
| [Used](EventType.Used.md) | Already processed event. |
| [ValidateCommand](EventType.ValidateCommand.md) | Validates a special command (e.g. copy & paste). |
| [ExecuteCommand](EventType.ExecuteCommand.md) | Execute a special command (eg. copy & paste). |
| [ContextClick](EventType.ContextClick.md) | User has right-clicked (or control-clicked on the mac). |
| [MouseEnterWindow](EventType.MouseEnterWindow.md) | Mouse entered a window (Editor views only). |
| [MouseLeaveWindow](EventType.MouseLeaveWindow.md) | Mouse left a window (Editor views only). |
| [TouchDown](EventType.TouchDown.md) | Direct manipulation device (finger, pen) touched the screen. |
| [TouchUp](EventType.TouchUp.md) | Direct manipulation device (finger, pen) left the screen. |
| [TouchMove](EventType.TouchMove.md) | Direct manipulation device (finger, pen) moved on the screen (drag). |
| [TouchEnter](EventType.TouchEnter.md) | Direct manipulation device (finger, pen) moving into the window (drag). |
| [TouchLeave](EventType.TouchLeave.md) | Direct manipulation device (finger, pen) moved out of the window (drag). |
| [TouchStationary](EventType.TouchStationary.md) | Direct manipulation device (finger, pen) stationary event (long touch down). |
