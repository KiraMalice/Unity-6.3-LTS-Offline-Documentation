---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.Android-defaultWindowWidth.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.Android-defaultWindowWidth.html"
source_sha256: 66e8de96bc815f5b8b446c386acbc17e598483abcd9a704a69d1455a9f1d1688
---

# [PlayerSettings.Android](PlayerSettings.Android.md).defaultWindowWidth

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static int defaultWindowWidth;
```

### Description

The default horizontal size of the Android Player window in pixels.

On Android phones and tablets that support multiple windows, this controls the width of the window when in the popup window mode.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Build;

public class DefaultWindowWidthSample : MonoBehaviour
{
    [MenuItem("Build/Default Window width Sample")]
    public static void BuildWindowWidthSample()
    {
        PlayerSettings.SetScriptingBackend(NamedBuildTarget.Android, ScriptingImplementation.IL2CPP);
        PlayerSettings.Android.targetArchitectures = AndroidArchitecture.ARM64;
        
        //Set default window width
        PlayerSettings.Android.defaultWindowWidth = 100;
        
        BuildPlayerOptions options = new BuildPlayerOptions();
        options.scenes = new[] { "Assets/Scenes/SampleScene.unity" };
        options.locationPathName = "Build/AndroidBuild.apk";
        options.target = BuildTarget.Android;
        options.targetGroup = BuildTargetGroup.Android;
        BuildPipeline.BuildPlayer(options);
    }
}
```
