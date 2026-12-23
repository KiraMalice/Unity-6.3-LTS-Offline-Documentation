---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EventType.MouseDown.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EventType.MouseDown.html"
source_sha256: e287dbd20a3d5d7b81ce75e2ba710dfc86444d0ac17aa04334cb0717bb235ee6
---

# [EventType](EventType.md).MouseDown

## Declaration

```csharp

```

### Description

Mouse button was pressed.

This event gets sent when any mouse button is pressed. Use [Event.button](Event-button.md) to determine which button was pressed down.  
  
Additional resources: [EventType](EventType.md), [Event.Use](Event.Use.md).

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
