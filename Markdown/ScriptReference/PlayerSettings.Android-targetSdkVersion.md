---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.Android-targetSdkVersion.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.Android-targetSdkVersion.html"
source_sha256: 4645ddf12ec6822cb01c9ff2aa4454373cb3348307e73d2b3531d08f5a488998
---

# [PlayerSettings.Android](PlayerSettings.Android.md).targetSdkVersion

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static AndroidSdkVersions targetSdkVersion;
```

### Description

The target API level of your application.

This value must be higher than or equal to minSdkVersion.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Build;

public class TargetSdkVersionSample : MonoBehaviour
{
    [MenuItem("Build/TargetSdkVersion Sample")]
    public static void BuildTargetSdkVersionSample()
    {
        PlayerSettings.SetScriptingBackend(NamedBuildTarget.Android, ScriptingImplementation.IL2CPP);
        PlayerSettings.Android.targetArchitectures = AndroidArchitecture.ARM64;

        //Set targetSdkversion
        PlayerSettings.Android.targetSdkVersion = AndroidSdkVersions.AndroidApiLevel30;

        BuildPlayerOptions options = new BuildPlayerOptions();
        options.scenes = new[] { "Assets/Scenes/SampleScene.unity" };
        options.locationPathName = "Build/AndroidBuild.apk";
        options.target = BuildTarget.Android;
        options.targetGroup = BuildTargetGroup.Android;
        BuildPipeline.BuildPlayer(options);
    }
}
```
