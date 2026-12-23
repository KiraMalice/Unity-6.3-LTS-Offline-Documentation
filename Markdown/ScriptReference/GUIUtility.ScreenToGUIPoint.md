---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIUtility.ScreenToGUIPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIUtility.ScreenToGUIPoint.html"
source_sha256: b865681af9598e785b5844f3aa7600490d650edc3246e050c35d6573f794e5ac
---

# [GUIUtility](GUIUtility.md).ScreenToGUIPoint

## Declaration

```csharp
public static Vector2 ScreenToGUIPoint(Vector2 screenPoint);
```

### Description

Convert a point from screen space to GUI position.

Used for reconverting values calculated from [GUIToScreenPoint](GUIUtility.GUIToScreenPoint.md)  
  
**Note:** In Unity the screen space **y** coordinate varies from zero at the top
edge of the window to a maximum at the bottom edge of the window. This is
different from what you might expect.  
  
Additional resources: [GUIUtility.GUIToScreenPoint](GUIUtility.GUIToScreenPoint.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Check the difference between the mouse position (Screen) and
    // the converted GUI positions because of the group.

    void OnGUI()
    {
        Vector2 screenPos = Event.current.mousePosition;
        GUI.BeginGroup(new Rect(10, 10, 100, 100));
        Vector2 convertedGUIPos = GUIUtility.ScreenToGUIPoint(screenPos);
        GUI.EndGroup();
        Debug.Log("Screen: " + screenPos + " GUI: " + convertedGUIPos);
    }
}
```
