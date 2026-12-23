---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PenStatus.Eraser.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PenStatus.Eraser.html"
source_sha256: beceb62e9be00a0867ce8288040153210557915fdb99dbdda2923aa48e37edbc
---

# [PenStatus](PenStatus.md).Eraser

## Declaration

```csharp

```

### Description

The pen is in erase mode.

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
                if (m_Event.penStatus == PenStatus.Eraser)
                    Debug.Log("Pen is in erase mode.");
            }
        else
            Debug.Log("Mouse Down.");                   //If it's not a pen event, it's a mouse event. 
        }
    }
}
```
