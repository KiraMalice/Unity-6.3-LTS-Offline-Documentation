---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.Android-forceSDCardPermission.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.Android-forceSDCardPermission.html"
source_sha256: 4cbc09048b3b73f8b08d7a7d4a1280a2ce53e06b5ef84101056311661c64dec3
---

# [PlayerSettings.Android](PlayerSettings.Android.md).forceSDCardPermission

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool forceSDCardPermission;
```

### Description

Force SD card permission.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Build;

public class ForceSDCardPermissionSample : MonoBehaviour
{
    [MenuItem("Build/ForceSDCardPermission Sample")]
    public static void BuildForceSDCardPermissionSample()
    {
        PlayerSettings.SetScriptingBackend(NamedBuildTarget.Android, ScriptingImplementation.IL2CPP);
        PlayerSettings.Android.targetArchitectures = AndroidArchitecture.ARM64;
        
        //Set forceSDCardPermission to true
        PlayerSettings.Android.forceSDCardPermission = true;
        
        BuildPlayerOptions options = new BuildPlayerOptions();
        options.scenes = new[] { "Assets/Scenes/SampleScene.unity" };
        options.locationPathName = "Build/AndroidBuild.apk";
        options.target = BuildTarget.Android;
        options.targetGroup = BuildTargetGroup.Android;
        BuildPipeline.BuildPlayer(options);
    }
}
```
