---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.Android-preferredInstallLocation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.Android-preferredInstallLocation.html"
source_sha256: 79be4019fc1da20cfac2643ae945d5b377ddc4deecdb50a25e2ede63957889d1
---

# [PlayerSettings.Android](PlayerSettings.Android.md).preferredInstallLocation

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static AndroidPreferredInstallLocation preferredInstallLocation;
```

### Description

Preferred application install location.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Build;

public class PreferredInstallLocationSample : MonoBehaviour
{
    [MenuItem("Build/Preferred Install Location Sample")]
    public static void BuildPreferredInstallLocationSample()
    {
        PlayerSettings.SetScriptingBackend(NamedBuildTarget.Android, ScriptingImplementation.IL2CPP);
        PlayerSettings.Android.targetArchitectures = AndroidArchitecture.ARM64;

        //Set preferredInstallLocation
        PlayerSettings.Android.preferredInstallLocation = AndroidPreferredInstallLocation.Auto;

        BuildPlayerOptions options = new BuildPlayerOptions();
        options.scenes = new[] { "Assets/Scenes/SampleScene.unity" };
        options.locationPathName = "Build/AndroidBuild.apk";
        options.target = BuildTarget.Android;
        options.targetGroup = BuildTargetGroup.Android;
        BuildPipeline.BuildPlayer(options);
    }
}
```
