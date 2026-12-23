---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Screen-fullScreen.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Screen-fullScreen.html"
source_sha256: f5af5ceea1cd99fbb9695885614d9b706ae7cb52085e8bd5f76409b551caa212
---

# [Screen](Screen.md).fullScreen

## Declaration

```csharp
public static bool fullScreen;
```

### Description

Enables full-screen mode for the application.

Use this property to toggle full-screen mode. The following example toggles between the application's current full-screen mode and windowed mode.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Toggle fullscreen
        Screen.fullScreen = !Screen.fullScreen;
    }
}
```

A full-screen switch doesn't happen immediately. The change takes effect when the current frame is finished.  
  
`Screen.fullScreen` is a simplified, Boolean alternative to [Screen.fullScreenMode](Screen-fullScreenMode.md). Setting it to true switches the application to the default full-screen mode configured in [PlayerSettings.fullScreenMode](PlayerSettings-fullScreenMode.md). If no valid default is set, Unity uses [FullScreenMode.FullScreenWindow](FullScreenMode.FullScreenWindow.md). Setting it to false switches the application to [FullScreenMode.Windowed](FullScreenMode.Windowed.md). Reading the property returns true for full-screen modes. It returns false for [FullScreenMode.Windowed](FullScreenMode.Windowed.md), and might also return false for [FullScreenMode.MaximizedWindow](FullScreenMode.MaximizedWindow.md) depending on the platform. To choose a specific full-screen mode, such as [FullScreenMode.ExclusiveFullScreen](FullScreenMode.ExclusiveFullScreen.md) or [FullScreenMode.MaximizedWindow](FullScreenMode.MaximizedWindow.md), use [Screen.fullScreenMode](Screen-fullScreenMode.md) instead. To change the resolution and full-screen mode together, use [Screen.SetResolution](Screen.SetResolution.md).  
  
**Notes:**

- `Screen.fullScreen` is read-only on iOS.
- When Stage Manager is enabled on iPadOS, the `Screen.fullScreen` remains true for the application built with [full-screen display mode](../Manual/class-PlayerSettingsiOS.md#Multitasking). The application maintains the full-screen resolution in supported orientations even when the Stage Manager scales the application.
