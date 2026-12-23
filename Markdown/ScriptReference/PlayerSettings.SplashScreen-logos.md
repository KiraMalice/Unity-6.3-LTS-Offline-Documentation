---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.SplashScreen-logos.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.SplashScreen-logos.html"
source_sha256: bc2b1c07b1cd3eed7e78f02002495ce7f2db4dcbefd22f07b22c8f52eb1aa79c
---

# [PlayerSettings.SplashScreen](PlayerSettings.SplashScreen.md).logos

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static SplashScreenLogo[] logos;
```

### Description

The collection of logos that is shown during the splash screen. Logos are drawn in ascending order, starting from index 0, followed by 1, etc etc.

```csharp
using UnityEngine;
using UnityEditor;

public class ExampleScript
{
    [MenuItem("SplashScreen/AssignLogos")]
    public static void AssignLogos()
    {
        var logos = new PlayerSettings.SplashScreenLogo[2];

        // Company logo
        Sprite companyLogo = (Sprite)AssetDatabase.LoadAssetAtPath("Assets/SplashScreen/company logo.jpg", typeof(Sprite));
        logos[0] = PlayerSettings.SplashScreenLogo.Create(2.5f, companyLogo);

        // Set the Unity logo to be drawn after the company logo.
        logos[1] = PlayerSettings.SplashScreenLogo.CreateWithUnityLogo();

        PlayerSettings.SplashScreen.logos = logos;
    }
}
```
