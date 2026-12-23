---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Event-current.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Event-current.html"
source_sha256: e0fe13e649f1207d1446c9ba418654ce2f24077cdd902bfb9643d59e2895e079
---

# [Event](Event.md).current

## Declaration

```csharp
public static Event current;
```

### Description

The current event that's being processed right now.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void OnGUI()
    {
        Debug.Log("Current detected event: " + Event.current);
    }
}
```
