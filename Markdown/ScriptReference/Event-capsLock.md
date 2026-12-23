---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Event-capsLock.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Event-capsLock.html"
source_sha256: 7d4fa6a9c7191e5f6b3696d2ced1af63058774aaf52d6e14d32abe80275ff438
---

# [Event](Event.md).capsLock

## Declaration

```csharp
public bool capsLock;
```

### Description

Is Caps Lock on? (Read Only)

Returns true if Caps Lock is switched on.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Creates a Label and prints CapsLock on/off
    // depending on the state of the capslock key.
    void OnGUI()
    {
        Event e = Event.current;
        if (e.capsLock)
        {
            GUI.Label(new Rect(10, 10, 100, 20), "CapsLock on.");
        }
        else
        {
            GUI.Label(new Rect(10, 10, 100, 20), "CapsLock off.");
        }
    }
}
```
