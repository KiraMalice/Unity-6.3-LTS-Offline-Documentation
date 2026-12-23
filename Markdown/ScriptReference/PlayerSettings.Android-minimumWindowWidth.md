---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.Android-minimumWindowWidth.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.Android-minimumWindowWidth.html"
source_sha256: 85b0e9bd51805dee7b2bff33627d44bc78d9e568b9ec48101079c3023cd218b2
---

# [PlayerSettings.Android](PlayerSettings.Android.md).minimumWindowWidth

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static int minimumWindowWidth;
```

### Description

The minimum horizontal size of the Android Player window in pixels.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Build;

public class MinimumWindowWidthSample : MonoBehaviour
{
    [MenuItem("Build/Minimum Window Width Sample")]
    public static void BuildMinimumWindowWidthSample()
    {
        PlayerSettings.SetScriptingBackend(NamedBuildTarget.Android, ScriptingImplementation.IL2CPP);
        PlayerSettings.Android.targetArchitectures = AndroidArchitecture.ARM64;

        //Set minimum window width to 300
        PlayerSettings.Android.minimumWindowWidth = 300;

        BuildPlayerOptions options = new BuildPlayerOptions();
        options.scenes = new[] { "Assets/Scenes/SampleScene.unity" };
        options.locationPathName = "Build/AndroidBuild.apk";
        options.target = BuildTarget.Android;
        options.targetGroup = BuildTargetGroup.Android;
        BuildPipeline.BuildPlayer(options);
    }
}
```
