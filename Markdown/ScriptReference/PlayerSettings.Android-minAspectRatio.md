---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.Android-minAspectRatio.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.Android-minAspectRatio.html"
source_sha256: 87e33a2ee159a55e7e338af607686d5044c80f7197e61b4cc8aa06064c0a5d9a
---

# [PlayerSettings.Android](PlayerSettings.Android.md).minAspectRatio

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static float minAspectRatio;
```

### Description

Minimum aspect ratio which is supported by the application.

This value is expressed as (longer dimension / shorter dimension) in decimal form. For example, if the minimum aspect ratio is 4:3, set this value to 1.33. This value needs to be greater than or equal to 1.0. By default it is set to 1.0.  
  
**Note**: This attribute is ignored if you enable PlayerSettings.resizeableActivity. This attribute is available from Android API level 29.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Build;

public class MinAspectRatioSample : MonoBehaviour
{
    [MenuItem("Build/MinAspectRatio Sample")]
    public static void BuildMinAspectRatioSample()
    {
        PlayerSettings.SetScriptingBackend(NamedBuildTarget.Android, ScriptingImplementation.IL2CPP);
        PlayerSettings.Android.targetArchitectures = AndroidArchitecture.ARM64;

        //Set min aspect ratio to 2.0f
        PlayerSettings.Android.minAspectRatio = 2.0f;

        BuildPlayerOptions options = new BuildPlayerOptions();
        options.scenes = new[] { "Assets/Scenes/SampleScene.unity" };
        options.locationPathName = "Build/AndroidBuild.apk";
        options.target = BuildTarget.Android;
        options.targetGroup = BuildTargetGroup.Android;
        BuildPipeline.BuildPlayer(options);
    }
}
```
