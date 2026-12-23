---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PenStatus.Inverted.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PenStatus.Inverted.html"
source_sha256: 771632fd545c3dc6cc154cdc06486531b3c8832548598774ce2c780de5915ee9
---

# [PenStatus](PenStatus.md).Inverted

## Declaration

```csharp

```

### Description

The pen is inverted.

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
                if (m_Event.penStatus == PenStatus.Inverted)
                    Debug.Log("The pen is inverted.");
            }
        else
            Debug.Log("Mouse Down.");                   //If it's not a pen event, it's a mouse event. 
        }
    }
}
```
