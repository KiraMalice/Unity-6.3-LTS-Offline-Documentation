---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.Android-splashScreenScale.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.Android-splashScreenScale.html"
source_sha256: 0ab7ae527fe34ecaa6839a2c2cd832085e7a50130fdffd7471fd8c87246d891c
---

# [PlayerSettings.Android](PlayerSettings.Android.md).splashScreenScale

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static AndroidSplashScreenScale splashScreenScale;
```

### Description

Android splash screen scale mode.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Build;

public class SplashScreenScaleSample : MonoBehaviour
{
    [MenuItem("Build/Splash Screen Scale Sample")]
    public static void BuildSplashScreenScaleSample()
    {
        PlayerSettings.SetScriptingBackend(NamedBuildTarget.Android, ScriptingImplementation.IL2CPP);
        PlayerSettings.Android.targetArchitectures = AndroidArchitecture.ARM64;

        //Set splashScreenScale to ScaleToFill
        PlayerSettings.Android.splashScreenScale = AndroidSplashScreenScale.ScaleToFill;

        BuildPlayerOptions options = new BuildPlayerOptions();
        options.scenes = new[] { "Assets/Scenes/SampleScene.unity" };
        options.locationPathName = "Build/AndroidBuild.apk";
        options.target = BuildTarget.Android;
        options.targetGroup = BuildTargetGroup.Android;
        BuildPipeline.BuildPlayer(options);
    }
}
```
