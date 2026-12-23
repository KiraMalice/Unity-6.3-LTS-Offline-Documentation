---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.Android-androidTVCompatibility.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.Android-androidTVCompatibility.html"
source_sha256: 22f5c032d94c3865e3c51a1170f21be101a10f96bb2ffea07971396d5d828b56
---

# [PlayerSettings.Android](PlayerSettings.Android.md).androidTVCompatibility

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool androidTVCompatibility;
```

### Description

Provide a build that is Android TV compatible.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Build;

public class AndroidTVCompatibilitySample : MonoBehaviour
{
    [MenuItem("Build/AndroidTV Compatibility Sample")]
    public static void BuildAndroidTVCompatibility()
    {
        PlayerSettings.SetScriptingBackend(NamedBuildTarget.Android, ScriptingImplementation.IL2CPP);
        PlayerSettings.Android.targetArchitectures = AndroidArchitecture.ARM64;

        //Set androidTVCompatiblility to true
        PlayerSettings.Android.androidTVCompatibility = true;

        BuildPlayerOptions options = new BuildPlayerOptions();
        options.scenes = new[] { "Assets/Scenes/SampleScene.unity" };
        options.locationPathName = "Build/AndroidBuild.apk";
        options.target = BuildTarget.Android;
        options.targetGroup = BuildTargetGroup.Android;
        BuildPipeline.BuildPlayer(options);
    }
}
```
