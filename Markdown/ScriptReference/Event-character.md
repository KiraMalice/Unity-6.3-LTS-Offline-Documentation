---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Event-character.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Event-character.html"
source_sha256: cb1ce2d4563b94dcd13e3981d3a9d4a8766a3093f59978023cfda41086a5bbf1
---

# [Event](Event.md).character

## Declaration

```csharp
public char character;
```

### Description

The character typed.

Used in [EventType.KeyDown](EventType.KeyDown.md) event. Note that [EventType.KeyUp](EventType.KeyUp.md) events might not contain
a character, only [Event.keyCode](Event-keyCode.md).  
  
Additional resources: [Event.keyCode](Event-keyCode.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void OnGUI()
    {
        Event e = Event.current;
        if (e.isKey)
        {
            Debug.Log("Detected character: " + e.character);
        }
    }
}
```
