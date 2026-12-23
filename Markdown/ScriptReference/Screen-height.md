---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Screen-height.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Screen-height.html"
source_sha256: a9e7b49923ceeaa4a6a1fc6fda6fe9ec110ef6f4e4c114d332d26ca95e12ddf7
---

# [Screen](Screen.md).height

## Declaration

```csharp
public static int height;
```

### Description

The current height of the screen window in pixels (Read Only).

This is the actual height of the Player window. In full-screen mode, it reflects the current resolution.  
  
**Note**: When accessed from the Editor events, such as [ContextMenu](ContextMenu.md) methods, inspector enable/disable actions, or custom Editor scripts, [Screen.width](Screen-width.md) and `Screen.height` return the current Game view window resolution in the Unity Editor. These properties do not reflect the resolution of the Player or target device in these contexts, including Simulator mode.

```csharp
using System.Collections;
using System.Collections.Generic;
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //Output the current screen window height in the console
        Debug.Log("Screen Height : " + Screen.height);
    }
}
```
