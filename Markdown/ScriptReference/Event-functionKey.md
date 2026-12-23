---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Event-functionKey.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Event-functionKey.html"
source_sha256: 8b06a9246c9f1ac015a9840e45e012f996778ca0ffc22aeede271c4ae19cc5d0
---

# [Event](Event.md).functionKey

## Declaration

```csharp
public bool functionKey;
```

### Description

Is the current keypress a function key? (Read Only)

Returns true if the current keypress is an arrow key, page up, page down, backspace, etc. key.
If this key needs special processing in order to work in text editing, `functionKey` is on.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Detects if a function Key was pressed. If a
    // function key was pressed, prints its key code.
    void OnGUI()
    {
        Event e = Event.current;
        if (e.functionKey)
        {
            Debug.Log("Pressed: " + e.keyCode);
        }
    }
}
```
