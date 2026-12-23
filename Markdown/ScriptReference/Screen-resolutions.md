---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Screen-resolutions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Screen-resolutions.html"
source_sha256: be3da23d2baaa61ccab1117017e895d183987d9dac38be95914b1fc2311bf57e
---

# [Screen](Screen.md).resolutions

## Declaration

```csharp
public static Resolution[] resolutions;
```

### Description

Returns all full-screen resolutions that the monitor supports (Read Only).

Unity dynamically returns the supported resolutions for the monitor on which the application window is currently displayed, sorting them first by width and then by ascending resolution.
**Important:** When using [FullScreenMode.ExclusiveFullScreen](FullScreenMode.ExclusiveFullScreen.md), use `Screen.resolutions` to determine which resolution to pass to [Screen.SetResolution](Screen.SetResolution.md), because `FullScreenMode.ExclusiveFullScreen` only works with supported resolutions. Passing an unsupported resolution can severely impact performance. All other full-screen modes support arbitrary resolutions without performance impact.

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    void Start()
    {
        Resolution[] resolutions = Screen.resolutions;

        // Print the resolutions
        foreach (var res in resolutions)
        {
            Debug.Log(res.width + "x" + res.height + " : " + res.refreshRateRatio);
        }
    }
}
```

**Note:** On MacOS devices that have a notch area, the resolution array contains resolutions that don't fit under the notch area and will be resized when applied.   
  
Additional resources: [Resolution](Resolution.md) structure, [SetResolution](Screen.SetResolution.md).
