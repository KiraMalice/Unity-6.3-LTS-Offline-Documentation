---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windowing.GameWindow.GetResolution.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windowing.GameWindow.GetResolution.html"
source_sha256: fea6ba78c4999ed16346c5e37521fea71bf4bb9e26b13ed467486266e1c48f2f
---

# [GameWindow](Windowing.GameWindow.md).GetResolution

## Declaration

```csharp
public Resolution GetResolution();
```

### Returns

**Resolution**
A [Resolution](Resolution.md) object that represents the current resolution of the window.

### Description

Gets the resolution of the window.

If the window is running in windowed mode, this function retrieves the window’s resolution, in contrast to [Screen.currentResolution](Screen-currentResolution.md), which returns the resolution of the display.
Note that the fetched resolution refresh rate defaults to 0 if retrieving the window's refresh rate isn't supported on the current platform.

```csharp
using UnityEngine;
using UnityEngine.Windowing;

public class WindowResolutionExample : MonoBehaviour
{
    void Start()
    {
        var window = GameWindow.Main;
        Resolution res = window.GetResolution();
        Debug.Log($"Resolution: {res.width}x{res.height} @ {res.refreshRate}Hz");
    }
}
```
