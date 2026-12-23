---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.SplashScreen-backgroundColor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.SplashScreen-backgroundColor.html"
source_sha256: 2c317035c54ebd4a2fc7b3f3fd5e83981b849aeac25539c4c51a6a37f52adbd4
---

# [PlayerSettings.SplashScreen](PlayerSettings.SplashScreen.md).backgroundColor

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static Color backgroundColor;
```

### Description

Sets the background color of the splash screen when no background image is used. The default background color is dark blue RGB(34.44,54).

On Android, use this property to set the background color for the static splash image. In this case, the selected background color blends with the static splash image based on the image transparency levels. Additionally, on Android Unity uses this color to hide the default automatic splash screen which appears on Android 12+ devices. This happens even if [PlayerSettings.SplashScreen.background](PlayerSettings.SplashScreen-background.md) is being set. Therefore, make sure that this color is set to match [PlayerSettings.SplashScreen.background](PlayerSettings.SplashScreen-background.md) image.
