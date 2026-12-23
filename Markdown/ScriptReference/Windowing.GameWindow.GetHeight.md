---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windowing.GameWindow.GetHeight.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windowing.GameWindow.GetHeight.html"
source_sha256: fba0e5967c0bad5a9ad0fbca7783433705cff4a7e5914fba3081852bc38eb2aa
---

# [GameWindow](Windowing.GameWindow.md).GetHeight

## Declaration

```csharp
public int GetHeight();
```

### Returns

**int**
The height of the window in pixels.

### Description

Gets the height of the window.

```csharp
using UnityEngine;
using UnityEngine.Windowing;

public class WindowHeightExample : MonoBehaviour
{
    void Start()
    {
        var window = GameWindow.Main;
        int height = window.GetHeight();
        Debug.Log($"Window height: {height}");
    }
}
```
