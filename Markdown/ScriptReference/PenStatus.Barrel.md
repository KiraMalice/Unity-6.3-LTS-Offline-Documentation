---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PenStatus.Barrel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PenStatus.Barrel.html"
source_sha256: b783d16494fefbb07c37ca7964f29413eefc919bc798cbd130ba4bc1b183786b
---

# [PenStatus](PenStatus.md).Barrel

## Declaration

```csharp

```

### Description

The barrel button on the pen is currently pressed.

On macOS, this flag will always correspond to the lower barrel button.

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
                if (m_Event.penStatus == PenStatus.Barrel)
                    Debug.Log("Barrel button on pen is down.");
            }
        else
            Debug.Log("Mouse Down.");                   //If it's not a pen event, it's a mouse event. 
        }
    }
}
```
