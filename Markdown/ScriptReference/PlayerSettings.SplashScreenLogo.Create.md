---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.SplashScreenLogo.Create.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.SplashScreenLogo.Create.html"
source_sha256: c6991ea593206ee1600d9e3d69a68163335284207b893f556ba1c25912567c9f
---

# [PlayerSettings.SplashScreenLogo](PlayerSettings.SplashScreenLogo.md).Create

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static PlayerSettings.SplashScreenLogo Create(float duration = k_MinLogoTime,
Sprite logo = null);
```

### Parameters

| Parameter | Description |
| --- | --- |
| duration | The total time in seconds that the logo will be shown. Note minimum time is 2 seconds. |
| logo | The logo [Sprite](Sprite.md) to display. |

### Returns

**SplashScreenLogo**
The new logo.

### Description

Creates a new Splash Screen logo with the provided duration and logo [Sprite](Sprite.md).
