---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PenStatus.None.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PenStatus.None.html"
source_sha256: 0cb384eee4d7203a1237e9835a897aaca1a15ae18a33fe8eedef0cab2ee25460
---

# [PenStatus](PenStatus.md).None

## Declaration

```csharp

```

### Description

The pen is in a neutral state.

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
            }
        else
            Debug.Log("Mouse Down.");                   //If it's not a pen event, it's a mouse event. 
        }
    }
}
```
