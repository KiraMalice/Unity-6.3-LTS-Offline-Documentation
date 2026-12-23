---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIUtility.GUIToScreenPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIUtility.GUIToScreenPoint.html"
source_sha256: ca600c651469f55048335c2e561f3c957b3b9899d7d9ac35b0555382935b571d
---

# [GUIUtility](GUIUtility.md).GUIToScreenPoint

## Declaration

```csharp
public static Vector2 GUIToScreenPoint(Vector2 guiPoint);
```

### Description

Convert a point from GUI position to screen space.

**Note:** In Unity the screen space **y** coordinate varies from zero at the top
edge of the window to a maximum at the bottom edge of the window. This is
different from what you might expect.  
  
Additional resources: [GUIUtility.ScreenToGUIPoint](GUIUtility.ScreenToGUIPoint.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Converts a GUICoordinate (affected by a group) to a Screen coordinate.

    void OnGUI()
    {
        Vector2 gPos = new Vector2(10, 10);
        GUI.BeginGroup(new Rect(10, 10, 100, 100));
        Vector2 convertedGUIPos = GUIUtility.GUIToScreenPoint(gPos);
        GUI.EndGroup();
        Debug.Log("GUI: " + gPos + " Screen: " + convertedGUIPos);
    }
}
```
