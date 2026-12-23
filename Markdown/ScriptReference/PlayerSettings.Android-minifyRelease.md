---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.Android-minifyRelease.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.Android-minifyRelease.html"
source_sha256: 5440fc526788bc9547d8ab6a2244805bf164d1799c0a8072d6cbade4deca94c4
---

# [PlayerSettings.Android](PlayerSettings.Android.md).minifyRelease

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool minifyRelease;
```

### Description

Enable to minify release build.

Enable to minify your java code in release configuration. Use proguard configuration file to control the process.  
  
**Note**: Minification can sometimes remove needed code and produce non-working binaries.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Build;

public class MinifyReleaseExample : MonoBehaviour
{
    [MenuItem("Build/Android Minify Release Example")]
    public static void MinifyRelease()
    {
        PlayerSettings.SetScriptingBackend(NamedBuildTarget.Android, ScriptingImplementation.IL2CPP);
        PlayerSettings.Android.targetArchitectures = AndroidArchitecture.ARM64;

        //Enable minify release
        PlayerSettings.Android.minifyRelease = true;

        BuildPlayerOptions options = new BuildPlayerOptions();
        options.scenes = new[] { "Assets/Scenes/SampleScene.unity" };
        options.locationPathName = "Builds/AndroidBuild.apk";
        options.target = BuildTarget.Android;
        options.targetGroup = BuildTargetGroup.Android;

        BuildPipeline.BuildPlayer(options);
    }
}
```
