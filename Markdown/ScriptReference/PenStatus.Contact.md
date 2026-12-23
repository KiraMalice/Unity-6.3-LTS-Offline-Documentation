---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PenStatus.Contact.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PenStatus.Contact.html"
source_sha256: dfea83f02a4af9f82ee36a106c0546d0a00644a3c64bf367b4b1d7f18ce01896
---

# [PenStatus](PenStatus.md).Contact

## Declaration

```csharp

```

### Description

The pen is in contact with the screen or tablet.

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
