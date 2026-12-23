---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.Android-reportGooglePlayAppDependencies.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.Android-reportGooglePlayAppDependencies.html"
source_sha256: e5939a63b67c25829a3b2b306dfd36cfb543f63b92163a5720e6bb0172dbbdf7
---

# [PlayerSettings.Android](PlayerSettings.Android.md).reportGooglePlayAppDependencies

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool reportGooglePlayAppDependencies;
```

### Description

Indicates whether to track application dependencies for Google Play Store verification.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Build;

public class ReportGooglePlayAppDependenciesSample : MonoBehaviour
{
    [MenuItem("Build/Report Google Play App Dependencies Sample")]
    public static void BuildReportGooglePlayAppDependenciesSample()
    {
        PlayerSettings.SetScriptingBackend(NamedBuildTarget.Android, ScriptingImplementation.IL2CPP);
        PlayerSettings.Android.targetArchitectures = AndroidArchitecture.ARM64;

        //Set reportGooglePlayAppDependencies to true
        PlayerSettings.Android.reportGooglePlayAppDependencies = true;

        BuildPlayerOptions options = new BuildPlayerOptions();
        options.scenes = new[] { "Assets/Scenes/SampleScene.unity" };
        options.locationPathName = "Build/AndroidBuild.apk";
        options.target = BuildTarget.Android;
        options.targetGroup = BuildTargetGroup.Android;
        BuildPipeline.BuildPlayer(options);
    }
}
```
