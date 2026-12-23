---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIContent-tooltip.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIContent-tooltip.html"
source_sha256: 67cb2b8aee1084de0045c5d0791d0d4106a05e8bf02a4fe9141944c3bd82c5a5
---

# [GUIContent](GUIContent.md).tooltip

## Declaration

```csharp
public string tooltip;
```

### Description

The tooltip of this element.

The tooltip associated with this content. Read GUItooltip to get the tooltip of the gui element the user is currently over.

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    void OnGUI()
    {
        GUI.Button(new Rect(0, 0, 100, 20), new GUIContent("A Button", "This is the tooltip"));
        // If the user hovers the mouse over the button, the global tooltip gets set
        GUI.Label(new Rect(0, 40, 100, 40), GUI.tooltip);
    }
}
```
