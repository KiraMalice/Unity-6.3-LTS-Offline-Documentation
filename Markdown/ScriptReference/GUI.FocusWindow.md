---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUI.FocusWindow.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUI.FocusWindow.html"
source_sha256: 960b603f976a523aba6523ffa740fff2f07314d5ab8f57dc76a4be1ede347039
---

# [GUI](GUI.md).FocusWindow

## Declaration

```csharp
public static void FocusWindow(int windowID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| windowID | The identifier used when you created the window in the [Window](GUI.Window.md) call. |

### Description

Make a window become the active window.

Additional resources: [GUI.UnfocusWindow](GUI.UnfocusWindow.md).

```csharp
// Draw 2 windows.
// When the first window is button-clicked focus on the other window.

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
        if (GUI.Button(new Rect(10, 20, 100, 20), "Focus other"))
            GUI.FocusWindow(1);
    }

    void DoMySecondWindow(int windowID)
    {
        if (GUI.Button(new Rect(10, 20, 100, 20), "Focus other"))
            GUI.FocusWindow(0);
    }
}
```
