---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GL-wireframe.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GL-wireframe.html"
source_sha256: eead251338ac25f29cb7047b3b9928e18c5a20804a48dba848fc0fbe1bb9209f
---

# [GL](GL.md).wireframe

## Declaration

```csharp
public static bool wireframe;
```

### Description

Should rendering be done in wireframe?

Turning on wireframe mode will affect all objects rendered after the call, until you turn
wireframe back off. In the Unity editor, wireframe mode is always turned off
before repainting any window.  
  
Note that some platforms, for example mobile (OpenGL ES) does not support
wireframe rendering.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Attach this script to a camera, this will make it render in wireframe
    void OnPreRender()
    {
        GL.wireframe = true;
    }

    void OnPostRender()
    {
        GL.wireframe = false;
    }
}
```
