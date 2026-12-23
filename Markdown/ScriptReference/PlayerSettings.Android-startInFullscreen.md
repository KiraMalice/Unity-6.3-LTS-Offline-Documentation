---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.Android-startInFullscreen.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.Android-startInFullscreen.html"
source_sha256: 9fe27d14420979b8eb6e8b44b92b13fde4b1944e2ec544ddb7ee8d9d370ffdcc
---

# [PlayerSettings.Android](PlayerSettings.Android.md).startInFullscreen

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool startInFullscreen;
```

### Description

Start in fullscreen mode.

If not set, Android displays the navigation bar while your game loads.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Build;

public class StartInFullscreenSample : MonoBehaviour
{
    [MenuItem("Build/Start in Fullscreen Sample")]
    public static void BuildStartInFullscreenSample()
    {
        PlayerSettings.SetScriptingBackend(NamedBuildTarget.Android, ScriptingImplementation.IL2CPP);
        PlayerSettings.Android.targetArchitectures = AndroidArchitecture.ARM64;

        //Set startInFullScreen to true
        PlayerSettings.Android.startInFullscreen = true;

        BuildPlayerOptions options = new BuildPlayerOptions();
        options.scenes = new[] { "Assets/Scenes/SampleScene.unity" };
        options.locationPathName = "Build/AndroidBuild.apk";
        options.target = BuildTarget.Android;
        options.targetGroup = BuildTargetGroup.Android;
        BuildPipeline.BuildPlayer(options);
    }
}
```
