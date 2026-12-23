---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Event-button.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Event-button.html"
source_sha256: b71d885bcb57b9da37118413b5cb19813c4985ed62be004ece91534cbd6ab6fd
---

# [Event](Event.md).button

## Declaration

```csharp
public int button;
```

### Description

Which mouse button was pressed.

0 means left mouse button, 1 means right mouse button, 2 means middle mouse button.
Used in [EventType.MouseDown](EventType.MouseDown.md) and [EventType.MouseUp](EventType.MouseUp.md) events.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Detect which mouse button is currently pressed
    // and print it.
    void OnGUI()
    {
        Event e = Event.current;
        if (e.button == 0 && e.isMouse)
        {
            Debug.Log("Left Click");
        }
        else if (e.button == 1)
        {
            Debug.Log("Right Click");
        }
        else if (e.button == 2)
        {
            Debug.Log("Middle Click");
        }
        else if (e.button > 2)
        {
            Debug.Log("Another button in the mouse clicked");
        }
    }
}
```
