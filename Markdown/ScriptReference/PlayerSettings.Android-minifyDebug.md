---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.Android-minifyDebug.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.Android-minifyDebug.html"
source_sha256: 6b7a52bc88cfc5a2527ca1e09a5ba1ea13c098772d5ab5ddddd2d763b102c9bd
---

# [PlayerSettings.Android](PlayerSettings.Android.md).minifyDebug

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool minifyDebug;
```

### Description

Enable to minify debug build.

Enable to minify your java code in debug (development) configuration. Use proguard configuration file to control the process.  
  
**Note:** Minification can sometimes remove needed code and produce non-working binaries.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Build;

public class MinifyDebugSample : MonoBehaviour
{
    [MenuItem("Build/Minify Debug Sample")]
    public static void BuilMinifyDebugSample()
    {
        PlayerSettings.SetScriptingBackend(NamedBuildTarget.Android, ScriptingImplementation.IL2CPP);
        PlayerSettings.Android.targetArchitectures = AndroidArchitecture.ARM64;

        //Set minifyDebug value to true
        PlayerSettings.Android.minifyDebug = true;

        BuildPlayerOptions options = new BuildPlayerOptions();
        options.scenes = new[] { "Assets/Scenes/SampleScene.unity" };
        options.locationPathName = "Build/AndroidBuild.apk";
        options.target = BuildTarget.Android;
        options.targetGroup = BuildTargetGroup.Android;
        BuildPipeline.BuildPlayer(options);
    }
}
```
