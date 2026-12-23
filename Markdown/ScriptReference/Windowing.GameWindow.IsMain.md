---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windowing.GameWindow.IsMain.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windowing.GameWindow.IsMain.html"
source_sha256: 19c2f6a3bec8d88de6abab2c68a62f782e7cf7693b284c4a4914ba2c14aa462a
---

# [GameWindow](Windowing.GameWindow.md).IsMain

## Declaration

```csharp
public bool IsMain();
```

### Returns

**bool**
True if this window is the main application window.

### Description

Returns true if this window is the main application window.

```csharp
using UnityEngine;
using UnityEngine.Windowing;

public class IsMainWindowExample : MonoBehaviour
{
    void Start()
    {
        var window = GameWindow.Main;
        bool isMain = window.IsMain();
        Debug.Log($"Is main window: {isMain}");
    }
}
```
