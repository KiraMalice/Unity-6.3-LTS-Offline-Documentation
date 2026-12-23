---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Event-mousePosition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Event-mousePosition.html"
source_sha256: 8653820ea1c04d80bdf57115c0e9b718b594b1c56de05d32bfd3d3051738e38e
---

# [Event](Event.md).mousePosition

## Declaration

```csharp
public Vector2 mousePosition;
```

### Description

The mouse position.

Used in [EventType.MouseMove](EventType.MouseMove.md) and [EventType.MouseDrag](EventType.MouseDrag.md) events. The top-left of the window returns (0, 0). The bottom-right returns (Screen.width, Screen.height).  
  
Additional resources: [Event.delta](Event-delta.md).

```csharp
using UnityEngine;
using System.Collections;

// print the mousePosition every 10th of a second

public class ExampleClass : MonoBehaviour
{
    private float range = 0.0f;

    void OnGUI()
    {
        range = range + Time.deltaTime;

        if (range > 0.1f)
        {
            Event e = Event.current;
            Debug.Log(e.mousePosition);
            range = 0.0f;
        }
    }
}
```
