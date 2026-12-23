---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUISkin-window.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUISkin-window.html"
source_sha256: 36a0ff512a571cf11dd476559be9eb4e2d24517001b1faa589eba370bd9b0b37
---

# [GUISkin](GUISkin.md).window

[Switch to Manual](../Manual/class-GUISkin.md "Go to GUISkin Component in the Manual")

## Declaration

```csharp
public GUIStyle window;
```

### Description

Style used by default for Window controls (Additional resources: [GUI.Window](GUI.Window.md)).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Modifies only the window style of the current GUISkin

    GUIStyle style;
    Rect windowRect = new Rect(20, 20, 120, 50);

    void OnGUI()
    {
        GUI.skin.window = style;
        windowRect = GUILayout.Window(0, windowRect, DoMyWindow, "My Window");
    }

    // Make the contents of the window
    void DoMyWindow(int windowID)
    {
        // This button will size to fit the window
        if (GUILayout.Button("Hello World"))
            print("Got a click");
    }
}
```
