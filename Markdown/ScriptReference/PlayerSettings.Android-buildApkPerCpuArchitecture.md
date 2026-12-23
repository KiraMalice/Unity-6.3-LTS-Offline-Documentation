---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.Android-buildApkPerCpuArchitecture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.Android-buildApkPerCpuArchitecture.html"
source_sha256: 39ee812673f8daa8c2c2d1c52a4fb5459c0050ba926cd613c3c8aafcfc139407
---

# [PlayerSettings.Android](PlayerSettings.Android.md).buildApkPerCpuArchitecture

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool buildApkPerCpuArchitecture;
```

### Description

Create a separate APK for each CPU architecture.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Build;

public class BuildApkPerCpuArchitectureSample : MonoBehaviour
{
    [MenuItem("Build/Build Apk Per Cpu Architecture Sample")]
    public static void BuildApkPerCpuArchitecture()
    {
        PlayerSettings.SetScriptingBackend(NamedBuildTarget.Android, ScriptingImplementation.IL2CPP);
        
        //Enabling buildApkPerCpuArchitecture
        PlayerSettings.Android.buildApkPerCpuArchitecture = true;
        
        BuildPlayerOptions options = new BuildPlayerOptions();
        options.scenes = new[] { "Assets/Scenes/SampleScene.unity" };
        options.locationPathName = "Build/AndroidBuild.apk";
        options.target = BuildTarget.Android;
        options.targetGroup = BuildTargetGroup.Android;
        BuildPipeline.BuildPlayer(options);
    }
}
```
