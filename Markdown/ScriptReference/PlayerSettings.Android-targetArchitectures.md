---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.Android-targetArchitectures.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.Android-targetArchitectures.html"
source_sha256: 7c7e85b134fdeca1e2b73b2c2ebe6d2b5e2ba81a5603fd9bd300b7bf7e885766
---

# [PlayerSettings.Android](PlayerSettings.Android.md).targetArchitectures

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static AndroidArchitecture targetArchitectures;
```

### Description

A set of CPU architectures for the Android build target.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Build;

public class TargetArchitecturesExample : MonoBehaviour
{
    [MenuItem("Build/Android Target Architectures Example")]
    public static void TargetArchitectures()
    {
        PlayerSettings.SetScriptingBackend(NamedBuildTarget.Android, ScriptingImplementation.IL2CPP);

        //Set the targetArchitecture to ARM64 AndroidAchitecture
        PlayerSettings.Android.targetArchitectures = AndroidArchitecture.ARM64;

        BuildPlayerOptions options = new BuildPlayerOptions();
        options.scenes = new[] { "Assets/Scenes/SampleScene.unity" };
        options.locationPathName = "Builds/AndroidBuild.apk";
        options.target = BuildTarget.Android;
        options.targetGroup = BuildTargetGroup.Android;

        BuildPipeline.BuildPlayer(options);
    }
}
```
