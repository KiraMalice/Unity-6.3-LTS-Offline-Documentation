---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings-visibleInBackground.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings-visibleInBackground.html"
source_sha256: a65310af482eb7dc7c0f645e457b288c44f64545d211712e3c24cb083db5e6d8
---

# [PlayerSettings](PlayerSettings.md).visibleInBackground

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool visibleInBackground;
```

### Description

On Windows, shows the application in the background if the Fullscreen Windowed mode is used.

This setting lets the Windows Standalone Player running in Fullscreen mode remain visible even if you switch to another app. Typically, doing so with the Alt+Tab shortcut minimizes the initial app, but this setting prevents this behavior and the game window continues to run in Fullscreen even when another app has focus. If you set **visibleInBackground** to false and you Alt+Tab out of the application, it will minimize. However, if you set **visibleInBackground** to true, the application will not minimize and remain visible behind other windows.

**Note:** When set to Fullscreen mode, the Unity app window cannot be minimized with most keyboard shortcuts, especially:

- Alt+Tab to switch to another app window won't minimize the Unity app.

- Windows+M to minimize the active window.

- The setting has no effect on ExclusiveFullscreen mode and it will always minimize.

Additionally, Windows+D shortcut will always force the app to minimize regardless of the **visibleInBackground** setting.
