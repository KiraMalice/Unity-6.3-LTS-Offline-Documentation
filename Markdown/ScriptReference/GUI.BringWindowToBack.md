---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUI.BringWindowToBack.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUI.BringWindowToBack.html"
source_sha256: 32abed052a881df6bfc5b35c444683066486e0fd371bd0027d7b2d102c979985
---

# [GUI](GUI.md).BringWindowToBack

## Declaration

```csharp
public static void BringWindowToBack(int windowID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| windowID | The identifier used when you created the window in the [Window](GUI.Window.md) call. |

### Description

Bring a specific window to back of the floating windows.

```csharp
// Draws 2 overlapped windows and when clicked on 1 window's button
// Brings the window to the back.

using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    private Rect windowRect = new Rect(20, 20, 120, 50);
    private Rect windowRect2 = new Rect(80, 20, 120, 50);
    void OnGUI()
    {
        windowRect = GUI.Window(0, windowRect, DoMyFirstWindow, "First");
        windowRect2 = GUI.Window(1, windowRect2, DoMySecondWindow, "Second");
    }

    void DoMyFirstWindow(int windowID)
    {
        if (GUI.Button(new Rect(10, 20, 100, 20), "Put Back"))
            GUI.BringWindowToBack(0);

        GUI.DragWindow(new Rect(0, 0, 10000, 20));
    }

    void DoMySecondWindow(int windowID)
    {
        if (GUI.Button(new Rect(10, 20, 100, 20), "Put Back"))
            GUI.BringWindowToBack(1);

        GUI.DragWindow(new Rect(0, 0, 10000, 20));
    }
}
```
