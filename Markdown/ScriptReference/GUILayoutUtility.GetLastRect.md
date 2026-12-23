---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUILayoutUtility.GetLastRect.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUILayoutUtility.GetLastRect.html"
source_sha256: d8d863a7bb73b14aef5ee30c8468341f96a7943e7a3eb47434919f9f8652dfc5
---

# [GUILayoutUtility](GUILayoutUtility.md).GetLastRect

## Declaration

```csharp
public static Rect GetLastRect();
```

### Returns

**Rect**
The last used rectangle.

### Description

Get the rectangle last used by GUILayout for a control.

Note that this only works during the Repaint event.

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    void OnGUI()
    {
        GUILayout.Button("My button");
        if (Event.current.type == EventType.Repaint &&
            GUILayoutUtility.GetLastRect().Contains(Event.current.mousePosition))
        {
            GUILayout.Label("Mouse over!");
        }
        else
        {
            GUILayout.Label("Mouse somewhere else");
        }
    }
}
```
