---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUILayout.MaxHeight.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUILayout.MaxHeight.html"
source_sha256: 12dd13468a4cf23eeb72f4c6bd6579766bdf420eedc0a91c2a10e6dbf2691719
---

# [GUILayout](GUILayout.md).MaxHeight

## Declaration

```csharp
public static GUILayoutOption MaxHeight(float maxHeight);
```

### Description

Option passed to a control to specify a maximum height.

![](../../StaticFiles/ScriptRefImages/GUILayoutMaxHeight.png)
  
*Maximum Height allowed for the window.*

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    // Draws a window you can resize between 80px and 200px height
    // Just click the box inside the window and move your mouse
    Rect windowRect = new Rect(10, 10, 100, 100);
    bool scaling = false;

    void OnGUI()
    {
        windowRect = GUILayout.Window(0, windowRect, ScalingWindow, "resizeable",
            GUILayout.MinHeight(80), GUILayout.MaxHeight(200));
    }

    void ScalingWindow(int windowID)
    {
        GUILayout.Box("", GUILayout.Width(20), GUILayout.Height(20));
        if (Event.current.type == EventType.MouseUp)
        {
            scaling = false;
        }
        else if (Event.current.type == EventType.MouseDown &&
                 GUILayoutUtility.GetLastRect().Contains(Event.current.mousePosition))
        {
            scaling = true;
        }

        if (scaling)
        {
            windowRect = new Rect(windowRect.x, windowRect.y,
                windowRect.width + Event.current.delta.x, windowRect.height + Event.current.delta.y);
        }
    }
}
```
