---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.Android-preferredDataLocation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.Android-preferredDataLocation.html"
source_sha256: e4ad6382737d192e139fa1150c6c2831111d85915d8a5cd4b20ee22458a70ef4
---

# [PlayerSettings.Android](PlayerSettings.Android.md).preferredDataLocation

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static AndroidPreferredDataLocation preferredDataLocation;
```

### Description

Preferred data location.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Build;

public class PreferredDataLocationSample : MonoBehaviour
{
    [MenuItem("Build/Preferred Data Location Sample")]
    public static void BuildPreferredDataLocationSample()
    {
        PlayerSettings.SetScriptingBackend(NamedBuildTarget.Android, ScriptingImplementation.IL2CPP);
        PlayerSettings.Android.targetArchitectures = AndroidArchitecture.ARM64;

        //Set preferredDataLocation
        PlayerSettings.Android.preferredDataLocation = AndroidPreferredDataLocation.PreferExternal;

        BuildPlayerOptions options = new BuildPlayerOptions();
        options.scenes = new[] { "Assets/Scenes/SampleScene.unity" };
        options.locationPathName = "Build/AndroidBuild.apk";
        options.target = BuildTarget.Android;
        options.targetGroup = BuildTargetGroup.Android;
        BuildPipeline.BuildPlayer(options);
    }
}
```
