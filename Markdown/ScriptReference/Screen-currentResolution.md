---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Screen-currentResolution.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Screen-currentResolution.html"
source_sha256: f7d3e64992a5902b3e4679990169f95360445c468976b073e951b445be88f44b
---

# [Screen](Screen.md).currentResolution

## Declaration

```csharp
public static Resolution currentResolution;
```

### Description

The current screen resolution (Read Only).

Returns the current screen resolution (read only). If the player is running in windowed mode, this returns the current resolution of the desktop. If you are working with VR devices, use [XRSettings.eyeTextureWidth](XR.XRSettings-eyeTextureWidth.md) and [XRSettings.eyeTextureHeight](XR.XRSettings-eyeTextureHeight.md) instead.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        print(Screen.currentResolution);
    }
}
```
