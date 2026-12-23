---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUI.UnfocusWindow.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUI.UnfocusWindow.html"
source_sha256: ec5d27fe6307ec335d6b491658a86445ed21c70e26de0ff272fc1a5137b319f4
---

# [GUI](GUI.md).UnfocusWindow

## Declaration

```csharp
public static void UnfocusWindow();
```

### Description

Remove focus from all windows.

Additional resources: [GUI.FocusWindow](GUI.FocusWindow.md).

```csharp
// Draws 2 windows. When one button is clicked unfocus the window.

using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    private Rect windowRect = new Rect(20, 20, 120, 50);
    private Rect windowRect2 = new Rect(20, 80, 120, 50);

    void OnGUI()
    {
        windowRect = GUI.Window(0, windowRect, DoMyFirstWindow, "First");
        windowRect2 = GUI.Window(1, windowRect2, DoMySecondWindow, "Second");
    }

    void DoMyFirstWindow(int windowID)
    {
        if (GUI.Button(new Rect(10, 20, 100, 20), "UnFocus"))
        {
            GUI.UnfocusWindow();
        }
    }

    void DoMySecondWindow(int windowID)
    {
        if (GUI.Button(new Rect(10, 20, 100, 20), "UnFocus"))
        {
            GUI.UnfocusWindow();
        }
    }
}
```
