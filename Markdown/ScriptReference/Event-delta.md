---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Event-delta.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Event-delta.html"
source_sha256: 4442526640b34482b3489172d3b00c76fcb737b35de59b69bd22eabeaee5e560
---

# [Event](Event.md).delta

## Declaration

```csharp
public Vector2 delta;
```

### Description

The relative movement of the mouse compared to last event.

Used in [EventType.MouseMove](EventType.MouseMove.md), [EventType.MouseDrag](EventType.MouseDrag.md), [EventType.ScrollWheel](EventType.ScrollWheel.md) events.  
  
Additional resources: [Event.mousePosition](Event-mousePosition.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Move the scroll wheel to determine
    // the X & Y scrolling amount.
    void OnGUI()
    {
        Event e = Event.current;
        if (e.isMouse)
        {
            Debug.Log(e.delta);
        }
    }
}
```
