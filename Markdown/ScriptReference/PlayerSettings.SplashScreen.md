---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.SplashScreen.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.SplashScreen.html"
source_sha256: 0cf717f61d1f2018890840f4eaf75c4a77d1b19c7d15fe8fd543d1ed0d9b1589
---

# SplashScreen

class in
UnityEditor

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp

```

### Description

Interface to splash screen player settings.

### Static Properties

| Property | Description |
| --- | --- |
| [animationBackgroundZoom](PlayerSettings.SplashScreen-animationBackgroundZoom.md) | The target zoom (from 0 to 1) for the background when it reaches the end of the SplashScreen animation's total duration. Only used when animationMode is AnimationMode.Custom. |
| [animationLogoZoom](PlayerSettings.SplashScreen-animationLogoZoom.md) | The target zoom (from 0 to 1) for the logo when it reaches the end of the logo animation's total duration. Only used when animationMode is AnimationMode.Custom. |
| [animationMode](PlayerSettings.SplashScreen-animationMode.md) | The type of animation applied during the splash screen. |
| [background](PlayerSettings.SplashScreen-background.md) | The background Sprite that is shown in landscape mode. Also shown in portrait mode if backgroundPortrait is null. |
| [backgroundColor](PlayerSettings.SplashScreen-backgroundColor.md) | Sets the background color of the splash screen when no background image is used. The default background color is dark blue RGB(34.44,54). |
| [backgroundPortrait](PlayerSettings.SplashScreen-backgroundPortrait.md) | The background Sprite that is shown in portrait mode. |
| [blurBackgroundImage](PlayerSettings.SplashScreen-blurBackgroundImage.md) | Determines whether Unity applies a blur effect to the background Sprite on the Splash Screen. |
| [drawMode](PlayerSettings.SplashScreen-drawMode.md) | Determines how the Unity logo should be drawn, if it is enabled. If no Unity logo exists in [logos] then the draw mode defaults to DrawMode.UnityLogoBelow. |
| [logos](PlayerSettings.SplashScreen-logos.md) | The collection of logos that is shown during the splash screen. Logos are drawn in ascending order, starting from index 0, followed by 1, etc etc. |
| [overlayOpacity](PlayerSettings.SplashScreen-overlayOpacity.md) | To increase the contrast between the background and logos, you apply an overlay color modifier. Use the overlay opacity to adjust the strength of this effect. |
| [show](PlayerSettings.SplashScreen-show.md) | Set this property to true to make the Splash Screen appear when the application is launched. Set this property to false to disable the Splash Screen. |
| [showUnityLogo](PlayerSettings.SplashScreen-showUnityLogo.md) | Set this to true to show the Unity logo during the Splash Screen. Set it to false to disable the Unity logo. |
| [unityLogoStyle](PlayerSettings.SplashScreen-unityLogoStyle.md) | The style to use for the Unity logo during the Splash Screen. |
