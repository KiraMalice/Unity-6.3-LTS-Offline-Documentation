---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windowing.GameWindow.GetLogicalDpi.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windowing.GameWindow.GetLogicalDpi.html"
source_sha256: 002437ac0a2f12c8346513102f253a6bcfe5c9a6802c321f861884391b1f4f7d
---

# [GameWindow](Windowing.GameWindow.md).GetLogicalDpi

## Declaration

```csharp
public float GetLogicalDpi();
```

### Returns

**float**
The logical DPI as a float.

### Description

Gets the logical DPI of the window.

Note that the logical DPI defaults to 0 if it's not supported by the platform.

```csharp
using UnityEngine;
using UnityEngine.Windowing;

public class LogicalDpiExample : MonoBehaviour
{
    void Start()
    {
        var window = GameWindow.Main;
        float dpi = window.GetLogicalDpi();
        Debug.Log($"Logical DPI: {dpi}");
    }
}
```
