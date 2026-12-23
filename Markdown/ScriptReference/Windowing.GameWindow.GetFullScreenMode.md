---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windowing.GameWindow.GetFullScreenMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windowing.GameWindow.GetFullScreenMode.html"
source_sha256: 8440689e1069636a321ea2a4a1518549c7a0723a7e686c4a8351c4ff4320dce9
---

# [GameWindow](Windowing.GameWindow.md).GetFullScreenMode

## Declaration

```csharp
public FullScreenMode GetFullScreenMode();
```

### Returns

**FullScreenMode**
The [FullScreenMode](FullScreenMode.md) of the window.

### Description

Gets the full-screen mode of the window.

```csharp
using UnityEngine;
using UnityEngine.Windowing;

public class FullScreenModeExample : MonoBehaviour
{
    void Start()
    {
        var window = GameWindow.Main;
        FullScreenMode mode = window.GetFullScreenMode();
        Debug.Log($"Fullscreen mode: {mode}");
    }
}
```
