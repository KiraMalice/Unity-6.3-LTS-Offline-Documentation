---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.SplashScreenLogo.CreateWithUnityLogo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.SplashScreenLogo.CreateWithUnityLogo.html"
source_sha256: 0d8a47b50c1fe530a6d59ed788880fafb04bcfcbae7b15c0a0e9defd830362be
---

# [PlayerSettings.SplashScreenLogo](PlayerSettings.SplashScreenLogo.md).CreateWithUnityLogo

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static PlayerSettings.SplashScreenLogo CreateWithUnityLogo(float duration = k_MinLogoTime);
```

### Parameters

| Parameter | Description |
| --- | --- |
| duration | The total time in seconds that the logo will be shown. Note minimum time is 2 seconds. |

### Returns

**SplashScreenLogo**
The new logo.

### Description

Creates a new Splash Screen logo with the provided duration and the unity logo.
