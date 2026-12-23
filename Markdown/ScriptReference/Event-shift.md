---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Event-shift.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Event-shift.html"
source_sha256: d1cad18c2b6c4af08561b7966e1353b469019d3b4e24d5db67216bab88be3acb
---

# [Event](Event.md).shift

## Declaration

```csharp
public bool shift;
```

### Description

Is Shift held down? (Read Only)

Returns true if any Shift key is held down.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Detects if the shift key was pressed
    void OnGUI()
    {
        Event e = Event.current;
        if (e.shift)
        {
            Debug.Log("Shift was pressed :O");
        }
    }
}
```
