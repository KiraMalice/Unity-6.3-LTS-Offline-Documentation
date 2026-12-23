---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.Android-minimumWindowHeight.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.Android-minimumWindowHeight.html"
source_sha256: 747917fad2f0d84abe36546a1979cfa44acfbd3ad51878f8ea57c62f8de8e384
---

# [PlayerSettings.Android](PlayerSettings.Android.md).minimumWindowHeight

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static int minimumWindowHeight;
```

### Description

The minimum vertical size of the Android Player window in pixels.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Build;

public class MinimumWindowHeightSample : MonoBehaviour
{
    [MenuItem("Build/Minimum Window Height Sample")]
    public static void BuildWindowHeightSample()
    {
        PlayerSettings.SetScriptingBackend(NamedBuildTarget.Android, ScriptingImplementation.IL2CPP);
        PlayerSettings.Android.targetArchitectures = AndroidArchitecture.ARM64;

        //Set minimum window Height to 300
        PlayerSettings.Android.minimumWindowHeight = 300;

        BuildPlayerOptions options = new BuildPlayerOptions();
        options.scenes = new[] { "Assets/Scenes/SampleScene.unity" };
        options.locationPathName = "Build/AndroidBuild.apk";
        options.target = BuildTarget.Android;
        options.targetGroup = BuildTargetGroup.Android;
        BuildPipeline.BuildPlayer(options);
    }
}
```
