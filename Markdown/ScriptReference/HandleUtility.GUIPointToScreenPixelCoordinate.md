---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HandleUtility.GUIPointToScreenPixelCoordinate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HandleUtility.GUIPointToScreenPixelCoordinate.html"
source_sha256: 2f11e3b0ea3847d9225cba0de65fd9ec089f1cbd5917c52a0955ee132b8ef74e
---

# [HandleUtility](HandleUtility.md).GUIPointToScreenPixelCoordinate

## Declaration

```csharp
public static Vector2 GUIPointToScreenPixelCoordinate(Vector2 guiPoint);
```

### Description

Converts a 2D GUI position to screen pixel coordinates.

The bottom-left of the screen or window is at (0, 0). The top-right of the screen or window is at ([Screen.width](Screen-width.md), [Screen.height](Screen-height.md)).  
  
Additional resources: [Input.mousePosition](Input-mousePosition.md) and [Camera.ScreenPointToRay](Camera.ScreenPointToRay.md).

```csharp
using UnityEngine;
using UnityEditor;

public class ExampleScript : MonoBehaviour
{
    public static Ray GUIPointToWorldRay(Vector2 guiPos, Camera camera)
    {
        Vector2 screenPixelPos = HandleUtility.GUIPointToScreenPixelCoordinate(guiPos);
        return Camera.main.ScreenPointToRay(screenPixelPos);
    }
}
```
