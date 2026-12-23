---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Event-control.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Event-control.html"
source_sha256: fd5c3d790b0a4346f60f9096db499fd0cd6093a4f1dcc9b36e4569ce468a1946
---

# [Event](Event.md).control

## Declaration

```csharp
public bool control;
```

### Description

Is Control key held down? (Read Only)

Returns true if any Control key is held down.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void OnGUI()
    {
        Event e = Event.current;
        if (e.control)
        {
            Debug.Log("Control was pressed.");
        }
    }
}
```
