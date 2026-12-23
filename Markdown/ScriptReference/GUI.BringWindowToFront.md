---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUI.BringWindowToFront.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUI.BringWindowToFront.html"
source_sha256: 12074e55c1c82fd24689fa44719373e36a942e485156ee3ea0475bdc72ea9e60
---

# [GUI](GUI.md).BringWindowToFront

## Declaration

```csharp
public static void BringWindowToFront(int windowID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| windowID | The identifier used when you created the window in the [Window](GUI.Window.md) call. |

### Description

Bring a specific window to front of the floating windows.

```csharp
// Draws 2 overlapped windows and when clicked on 1 window's button
// Brings the other window to the front.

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
        if (GUI.Button(new Rect(10, 20, 100, 20), "Bring to front"))
            GUI.BringWindowToFront(1); // Bring the 2nd window to front

        GUI.DragWindow(new Rect(0, 0, 10000, 20));
    }

    void DoMySecondWindow(int windowID)
    {
        if (GUI.Button(new Rect(10, 20, 100, 20), "Bring to front"))
            GUI.BringWindowToFront(0); // Bring the 1rst window to front

        GUI.DragWindow(new Rect(0, 0, 10000, 20));
    }
}
```
