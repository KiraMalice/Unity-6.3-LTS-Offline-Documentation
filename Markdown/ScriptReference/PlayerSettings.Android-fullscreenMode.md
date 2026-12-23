---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.Android-fullscreenMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.Android-fullscreenMode.html"
source_sha256: 563c76ced6da10a27bd26531a092d98fa3997d9cac0bcae07bc928234e01969f
---

# [PlayerSettings.Android](PlayerSettings.Android.md).fullscreenMode

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static FullScreenMode fullscreenMode;
```

### Description

The display mode for Android Player builds of your application.

Android supports `FullScreenMode.Windowed` and `FullScreenMode.FullScreenWindow`. For more information, refer to [FullScreenMode](FullScreenMode.md)

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Build;

public class FullscreenModeSample : MonoBehaviour
{
    [MenuItem("Build/fullscreenMode Sample")]
    public static void BuildFullscreenModeSample()
    {
        PlayerSettings.SetScriptingBackend(NamedBuildTarget.Android, ScriptingImplementation.IL2CPP);
        PlayerSettings.Android.targetArchitectures = AndroidArchitecture.ARM64;
        
        //Set full screen mode to windowed
        PlayerSettings.Android.fullscreenMode = FullScreenMode.Windowed;
        
        BuildPlayerOptions options = new BuildPlayerOptions();
        options.scenes = new[] { "Assets/Scenes/SampleScene.unity" };
        options.locationPathName = "Build/AndroidBuild.apk";
        options.target = BuildTarget.Android;
        options.targetGroup = BuildTargetGroup.Android;
        BuildPipeline.BuildPlayer(options);
    }
}
```
