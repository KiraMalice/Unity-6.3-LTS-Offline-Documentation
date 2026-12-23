---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windowing.GameWindow.GetWidth.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windowing.GameWindow.GetWidth.html"
source_sha256: 6cd792fe4791176fba387f9f79e3918fe5e83a031a7cc9b8681cb06362d83530
---

# [GameWindow](Windowing.GameWindow.md).GetWidth

## Declaration

```csharp
public int GetWidth();
```

### Returns

**int**
The width of the window in pixels.

### Description

Gets the width of the window.

```csharp
using UnityEngine;
using UnityEngine.Windowing;

public class WindowWidthExample : MonoBehaviour
{
    void Start()
    {
        var window = GameWindow.Main;
        int width = window.GetWidth();
        Debug.Log($"Window width: {width}");
    }
}
```
