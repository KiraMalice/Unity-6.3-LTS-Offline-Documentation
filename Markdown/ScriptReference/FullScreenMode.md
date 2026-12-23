---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/FullScreenMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/FullScreenMode.html"
source_sha256: dde87b705533786e04147c5a020f06e5edbd0ea4dce4b2e83ac569826155c13c
---

# FullScreenMode

enumeration

## Declaration

```csharp

```

### Description

Options for the application's full-screen mode, such as windowed or exclusive full-screen. For information on platform compatibility, refer to the description of each mode.

Use this enum with [Screen.fullScreenMode](Screen-fullScreenMode.md) to query or change the application's full-screen mode at runtime. To set the default mode that the Player uses at startup, use [PlayerSettings.fullScreenMode](PlayerSettings-fullScreenMode.md), or [PlayerSettings.Android.fullscreenMode](PlayerSettings.Android-fullscreenMode.md) on Android.  
  
The following example sets the application's full-screen mode at runtime from a [MonoBehaviour](MonoBehaviour.md) component attached to an active GameObject in the scene. Unity applies the new mode at the end of the current frame.  
  
Additional resources: [Screen.fullScreenMode](Screen-fullScreenMode.md), [PlayerSettings.fullScreenMode](PlayerSettings-fullScreenMode.md), [PlayerSettings.Android.fullscreenMode](PlayerSettings.Android-fullscreenMode.md).

```csharp
using UnityEngine;

public class FullScreenModeExample : MonoBehaviour
{
    void Start()
    {
        // Switch to borderless full-screen window mode.
        Screen.fullScreenMode = FullScreenMode.FullScreenWindow;
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [ExclusiveFullScreen](FullScreenMode.ExclusiveFullScreen.md) | Windows platforms only. Sets your application so it has sole full-screen use of a display. |
| [FullScreenWindow](FullScreenMode.FullScreenWindow.md) | All platforms. Sets your application window to the full-screen native display resolution, covering the whole screen. |
| [MaximizedWindow](FullScreenMode.MaximizedWindow.md) | Windows and macOS platforms only. Sets your application window to the operating system's definition of maximized. |
| [Windowed](FullScreenMode.Windowed.md) | Desktop platforms only. Sets your application to a standard, movable window that's not full screen. |
