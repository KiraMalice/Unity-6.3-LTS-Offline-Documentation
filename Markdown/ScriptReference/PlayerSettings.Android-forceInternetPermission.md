---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.Android-forceInternetPermission.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.Android-forceInternetPermission.html"
source_sha256: 2ae5f36df86d4cf752e2f766d0178b0372bc004b7425d5177b6c64dff4a00ff9
---

# [PlayerSettings.Android](PlayerSettings.Android.md).forceInternetPermission

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool forceInternetPermission;
```

### Description

Force internet permission flag.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Build;

public class ForceInternetPermissionSample : MonoBehaviour
{
    [MenuItem("Build/ForceInternetPermission Sample")]
    public static void BuildForceInternetPermissionSample()
    {
        PlayerSettings.SetScriptingBackend(NamedBuildTarget.Android, ScriptingImplementation.IL2CPP);
        PlayerSettings.Android.targetArchitectures = AndroidArchitecture.ARM64;
        
        //Set forceInternetPermission to true
        PlayerSettings.Android.forceInternetPermission = true;
        
        BuildPlayerOptions options = new BuildPlayerOptions();
        options.scenes = new[] { "Assets/Scenes/SampleScene.unity" };
        options.locationPathName = "Build/AndroidBuild.apk";
        options.target = BuildTarget.Android;
        options.targetGroup = BuildTargetGroup.Android;
        BuildPipeline.BuildPlayer(options);
    }
}
```
