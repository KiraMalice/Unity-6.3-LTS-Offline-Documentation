---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.Android-maxAspectRatio.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.Android-maxAspectRatio.html"
source_sha256: 8ce8b61d73904447da46dfd432abf2380662b18ba8f41a304362057351a9ade5
---

# [PlayerSettings.Android](PlayerSettings.Android.md).maxAspectRatio

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static float maxAspectRatio;
```

### Description

Maximum aspect ratio supported by the application.

This value is expressed as (longer dimension / shorter dimension) in decimal form. It can't be set to a value lower than `1.86` which approximately matches the older widescreen device aspect ratio of `17:9(16.74:9)`. By default, it is set to `2.4` which means the application supports all devices with aspect ratio up to `21.6:9`. For more information, refer to [Support different screen sizes](https://developer.android.com/guide/practices/screens-distribution#maxAspectRatio).

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Build;

public class MaxAspectRatio : MonoBehaviour
{
    [MenuItem("Build/Android Max Aspect Ratio Example")]
    public static void AndroidArchitectures()
    {
        PlayerSettings.SetScriptingBackend(NamedBuildTarget.Android, ScriptingImplementation.IL2CPP);
        PlayerSettings.Android.targetArchitectures = AndroidArchitecture.ARM64;

        //Set the maxAspectRatio to the default value
        PlayerSettings.Android.maxAspectRatio = 2.4f;

        BuildPlayerOptions options = new BuildPlayerOptions();
        options.scenes = new[] { "Assets/Scenes/SampleScene.unity" };
        options.locationPathName = "Builds/AndroidBuild.apk";
        options.target = BuildTarget.Android;
        options.targetGroup = BuildTargetGroup.Android;

        BuildPipeline.BuildPlayer(options);
    }
}
```
