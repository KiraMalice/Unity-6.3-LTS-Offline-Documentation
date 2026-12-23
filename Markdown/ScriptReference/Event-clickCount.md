---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Event-clickCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Event-clickCount.html"
source_sha256: 74926f22b0357dc5a41ed495cd65f81e8ff2e274c03df1652fff0f9b52140078
---

# [Event](Event.md).clickCount

## Declaration

```csharp
public int clickCount;
```

### Description

How many consecutive mouse clicks have we received.

Used in [EventType.MouseDown](EventType.MouseDown.md) event; use this to differentiate between a single and double clicks.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void OnGUI()
    {
        Event e = Event.current;
        if (e.isMouse)
        {
            Debug.Log("Mouse clicks: " + e.clickCount);
        }
    }
}
```
