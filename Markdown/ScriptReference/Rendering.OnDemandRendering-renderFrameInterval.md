---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.OnDemandRendering-renderFrameInterval.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.OnDemandRendering-renderFrameInterval.html"
source_sha256: 0c6e47ea0c5ace47200f94453bc578d01421f75089678fdf37abe2b7541e694b
---

# [OnDemandRendering](Rendering.OnDemandRendering.md).renderFrameInterval

## Declaration

```csharp
public static int renderFrameInterval;
```

### Description

Get or set the current frame rate interval. To restore rendering back to the value of [Application.targetFrameRate](Application-targetFrameRate.md) or [QualitySettings.vSyncCount](QualitySettings-vSyncCount.md) set this to 0 or 1.

```csharp
using UnityEngine;
using UnityEngine.Rendering;

// This example shows how to get and set the current frame rate interval and what you can do with that information.
public class Example : MonoBehaviour
{
    void Start()
    {
        QualitySettings.vSyncCount = 0;
        Application.targetFrameRate = 60;
        OnDemandRendering.renderFrameInterval = 6;
    }

    void Update()
    {
        if (Input.GetMouseButton(0) || (Input.touchCount > 0))
        {
            // If the mouse button or a finger is down render at 60 FPS (every frame).
            OnDemandRendering.renderFrameInterval = 1;
        }
        else
        {
            // If there isn't any input then we can go back to 10 FPS (every 6 frames).
            OnDemandRendering.renderFrameInterval = 6;
        }

        // We've decided to lower the frame rate by increasing the frame interval. Perhaps in a pause menu.
        // There may be some other systems that we don't need at that time.
        if (OnDemandRendering.renderFrameInterval > 1)
        {
            // Disable physics
            Physics.autoSimulation = false;

            // Disable other systems or turn down audio volume for example.
        }
        else
        {
            // If we are back to the normal framerate turn physics back on.
            Physics.autoSimulation = true;
        }
    }
}
```
