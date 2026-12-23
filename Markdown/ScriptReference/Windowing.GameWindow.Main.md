---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windowing.GameWindow.Main.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windowing.GameWindow.Main.html"
source_sha256: 7129f4c17f60fad5f4222f8ccbc533da6dbf7f83c8d85465f8a9f8a8de550aae
---

# [GameWindow](Windowing.GameWindow.md).Main

## Declaration

```csharp
public static Windowing.GameWindow Main;
```

### Returns

**GameWindow**
The main [GameWindow](Windowing.GameWindow.md) instance.

### Description

Gets the main window of the application.

Returns the main window without allocating memory on repeated calls. This property is not thread-safe; use only from the main thread.

```csharp
using UnityEngine;
using UnityEngine.Windowing;

public class MainWindowExample : MonoBehaviour
{
    void Start()
    {
        GameWindow mainWindow = GameWindow.Main;
        Debug.Log(mainWindow != null ? "Main window acquired." : "No main window.");
    }
}
```
