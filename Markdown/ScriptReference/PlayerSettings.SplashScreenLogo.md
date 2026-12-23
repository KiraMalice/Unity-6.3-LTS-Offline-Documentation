---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.SplashScreenLogo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.SplashScreenLogo.html"
source_sha256: 388e27732a35424274d88d11e119a505631f98bd89ad78bedec5f4cf142ac70f
---

# SplashScreenLogo

struct in
UnityEditor

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp

```

### Description

A single logo that is shown during the Splash Screen. Controls the [Sprite](Sprite.md) that is displayed and its duration.

### Static Properties

| Property | Description |
| --- | --- |
| [unityLogo](PlayerSettings.SplashScreenLogo-unityLogo.md) | The Unity logo Sprite. |

### Properties

| Property | Description |
| --- | --- |
| [duration](PlayerSettings.SplashScreenLogo-duration.md) | The total time in seconds for which the logo is shown. The minimum duration is 2 seconds. |
| [logo](PlayerSettings.SplashScreenLogo-logo.md) | The Sprite that is shown during this logo. If this is null, then no logo will be displayed for the duration. |

### Static Methods

| Method | Description |
| --- | --- |
| [Create](PlayerSettings.SplashScreenLogo.Create.md) | Creates a new Splash Screen logo with the provided duration and logo Sprite. |
| [CreateWithUnityLogo](PlayerSettings.SplashScreenLogo.CreateWithUnityLogo.md) | Creates a new Splash Screen logo with the provided duration and the unity logo. |
