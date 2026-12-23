---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.Android-minSdkVersion.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.Android-minSdkVersion.html"
source_sha256: d2bb3453beab52b040f62c49046eb5559e4bb6f74307ccf816ff74d29ce62a59
---

# [PlayerSettings.Android](PlayerSettings.Android.md).minSdkVersion

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static AndroidSdkVersions minSdkVersion;
```

### Description

The minimum API level required for your application to run.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Build;

public class MinSdkVersionSample : MonoBehaviour
{
    [MenuItem("Build/MinSdkVersion Sample")]
    public static void BuildMinSdkVersionSample()
    {
        PlayerSettings.SetScriptingBackend(NamedBuildTarget.Android, ScriptingImplementation.IL2CPP);
        PlayerSettings.Android.targetArchitectures = AndroidArchitecture.ARM64;

        //Set minimum SDK version
        PlayerSettings.Android.minSdkVersion = AndroidSdkVersions.AndroidApiLevel30;

        BuildPlayerOptions options = new BuildPlayerOptions();
        options.scenes = new[] { "Assets/Scenes/SampleScene.unity" };
        options.locationPathName = "Build/AndroidBuild.apk";
        options.target = BuildTarget.Android;
        options.targetGroup = BuildTargetGroup.Android;
        BuildPipeline.BuildPlayer(options);
    }
}
```
