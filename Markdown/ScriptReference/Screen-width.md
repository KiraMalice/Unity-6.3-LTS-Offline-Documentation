---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Screen-width.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Screen-width.html"
source_sha256: a43982ea5ed4c5737fc8fc4e9e182fcbe2fc7e3caede70f40492a7e15951c62d
---

# [Screen](Screen.md).width

## Declaration

```csharp
public static int width;
```

### Description

The current width of the screen window in pixels (Read Only).

This is the actual width of the Player window. In full-screen mode, it also reflects the current resolution.  
  
**Note**: When accessed from the Editor events, such as [ContextMenu](ContextMenu.md) methods, inspector enable/disable actions, or custom Editor scripts, `Screen.width` and [Screen.height](Screen-height.md) return the current Game view window resolution in the Unity Editor. These properties do not reflect the resolution of the Player or target device in these contexts, including Simulator mode.

```csharp
using System.Collections;
using System.Collections.Generic;
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //Output the current screen window width in the console
        Debug.Log("Screen Width : " + Screen.width);
    }
}
```
