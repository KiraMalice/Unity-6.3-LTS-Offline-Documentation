---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.Android-optimizedFramePacing.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.Android-optimizedFramePacing.html"
source_sha256: 9c6db43c74b2fa77a766c2c15a295bc04f7265ed095e83d658bc60b3db26e460
---

# [PlayerSettings.Android](PlayerSettings.Android.md).optimizedFramePacing

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool optimizedFramePacing;
```

### Description

Enable optimized frame pacing.

Enable this option to allow Unity to evenly distribute frames for less variance in framerate, creating a smoother gameplay.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Build;

public class FramePacingExample : MonoBehaviour
{
    [MenuItem("Build/Android Frame Pacing Example")]
    public static void FramePacing()
    {
        PlayerSettings.SetScriptingBackend(NamedBuildTarget.Android, ScriptingImplementation.IL2CPP);
        PlayerSettings.Android.targetArchitectures = AndroidArchitecture.ARM64;

        PlayerSettings.Android.optimizedFramePacing = true;

        BuildPlayerOptions options = new BuildPlayerOptions();
        options.scenes = new[] { "Assets/Scenes/SampleScene.unity" };
        options.locationPathName = "Builds/AndroidBuild.apk";
        options.target = BuildTarget.Android;
        options.targetGroup = BuildTargetGroup.Android;

        BuildPipeline.BuildPlayer(options);
    }
}
```
