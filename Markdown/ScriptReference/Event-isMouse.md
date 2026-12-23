---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Event-isMouse.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Event-isMouse.html"
source_sha256: 28a7975aa08f75e8cecbc7e161684c0f44856bc125693ce239e2fa54bc6d9863
---

# [Event](Event.md).isMouse

## Declaration

```csharp
public bool isMouse;
```

### Description

Is this event a mouse event? (Read Only)

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Detects any mouse event
    void OnGUI()
    {
        Event e = Event.current;
        if (e.isMouse)
        {
            Debug.Log("Detected a mouse event!");
        }
    }
}
```
