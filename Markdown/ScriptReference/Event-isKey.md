---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Event-isKey.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Event-isKey.html"
source_sha256: c1b703081e148680fe747e0a5fd0f28134297a05a258893447db400f81029b8d
---

# [Event](Event.md).isKey

## Declaration

```csharp
public bool isKey;
```

### Description

Is this event a keyboard event? (Read Only)

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Detects any keyboard event
    void OnGUI()
    {
        Event e = Event.current;
        if (e.isKey)
        {
            Debug.Log("Detected a keyboard event!");
        }
    }
}
```
