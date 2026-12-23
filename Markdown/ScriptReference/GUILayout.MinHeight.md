---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUILayout.MinHeight.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUILayout.MinHeight.html"
source_sha256: e8ff6d9fcafbfe4592d0cde8aa95941225b88ea1bd9ab4a75a5ca5b58c1fc9bb
---

# [GUILayout](GUILayout.md).MinHeight

## Declaration

```csharp
public static GUILayoutOption MinHeight(float minHeight);
```

### Description

Option passed to a control to specify a minimum height.

![](../../StaticFiles/ScriptRefImages/GUILayoutMinHeight.png)
  
*Minimum height for a window.*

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
