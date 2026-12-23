---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUI-backgroundColor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUI-backgroundColor.html"
source_sha256: 304e5261d9f51416754241ed74929dde199651a19da3774e99f884d06748063c
---

# [GUI](GUI.md).backgroundColor

## Declaration

```csharp
public static Color backgroundColor;
```

### Description

Global tinting color for all background elements rendered by the GUI.

This gets multiplied by [color](GUI-color.md).  
  
Additional resources: [contentColor](GUI-contentColor.md), [color](GUI-color.md).  
  
![](../../StaticFiles/ScriptRefImages/GUIBackgroundColor.png)  
*Yellow Background color applied to a button.*

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void OnGUI()
    {
        GUI.backgroundColor = Color.yellow;
        GUI.Button(new Rect(10, 10, 70, 30), "A button");
    }
}
```
