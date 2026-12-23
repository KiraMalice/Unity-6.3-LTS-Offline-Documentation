---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.Android-defaultWindowHeight.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.Android-defaultWindowHeight.html"
source_sha256: 7a5cc45d19b405cb1a5bac6c9e006ead6c843157607ae501d8f5984fe6304767
---

# [PlayerSettings.Android](PlayerSettings.Android.md).defaultWindowHeight

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static int defaultWindowHeight;
```

### Description

The default vertical size of the Android Player window in pixels.

On Android phones and tablets that support multiple windows, this controls the height of the window when in the popup window mode.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Build;

public class DefaultWindowHeightSample : MonoBehaviour
{
    [MenuItem("Build/Default Window Height Sample")]
    public static void BuildWindowHeightSample()
    {
        PlayerSettings.SetScriptingBackend(NamedBuildTarget.Android, ScriptingImplementation.IL2CPP);
        PlayerSettings.Android.targetArchitectures = AndroidArchitecture.ARM64;
        
        //Set default window height
        PlayerSettings.Android.defaultWindowHeight = 100;
        
        BuildPlayerOptions options = new BuildPlayerOptions();
        options.scenes = new[] { "Assets/Scenes/SampleScene.unity" };
        options.locationPathName = "Build/AndroidBuild.apk";
        options.target = BuildTarget.Android;
        options.targetGroup = BuildTargetGroup.Android;
        BuildPipeline.BuildPlayer(options);
    }
}
```
