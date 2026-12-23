---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUI-contentColor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUI-contentColor.html"
source_sha256: ed9e7a03a9f888b561931fe2a7711ae4f2a0d656505f2672b9a25ca6e3007443
---

# [GUI](GUI.md).contentColor

## Declaration

```csharp
public static Color contentColor;
```

### Description

Tinting color for all text rendered by the GUI.

This gets multiplied by [color](GUI-color.md).  
  
Additional resources: [backgroundColor](GUI-backgroundColor.md), [color](GUI-color.md).  
  
![](../../StaticFiles/ScriptRefImages/GUIContentColor.png)  
*Yellow content color (font) in a button.*

```csharp
// Tints with yellow the letters of the button.

using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void OnGUI()
    {
        GUI.contentColor = Color.yellow;
        GUI.Button(new Rect(10, 10, 70, 30), "A button");
    }
}
```
