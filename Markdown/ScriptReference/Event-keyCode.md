---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Event-keyCode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Event-keyCode.html"
source_sha256: 6a0e421dea0617b52c1a511194ddf2be8d1743eac40991c4ff5f1515b7736eee
---

# [Event](Event.md).keyCode

## Declaration

```csharp
public KeyCode keyCode;
```

### Description

The raw key code for keyboard events.

Used in [EventType.KeyDown](EventType.KeyDown.md) and [EventType.KeyUp](EventType.KeyUp.md) events; this returns [KeyCode](KeyCode.md) value
that matches the physical keyboard key. Use this for handling cursor keys,
function keys etc.  
  
Additional resources: [Event.character](Event-character.md).

```csharp
// Detects keys pressed and prints their keycode

using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void OnGUI()
    {
        Event e = Event.current;
        if (e.isKey)
        {
            Debug.Log("Detected key code: " + e.keyCode);
        }
    }
}
```
