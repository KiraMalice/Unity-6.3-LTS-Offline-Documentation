---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.Android-runWithoutFocus.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.Android-runWithoutFocus.html"
source_sha256: ffe57244e332a56b06c15cef1aa3bf0c29771f6535f48a7de5b9b09567193657
---

# [PlayerSettings.Android](PlayerSettings.Android.md).runWithoutFocus

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool runWithoutFocus;
```

### Description

Allows your application to continue to run even when it’s not in focus.

When enabled, the application keeps running even when not in focus and remains visible on devices that support split-screen mode. When disabled, the application pauses but remains visible.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Build;

public class RunWithoutFocusSample : MonoBehaviour
{
    [MenuItem("Build/RunWithoutFocus Sample")]
    public static void BuildRunWithoutFocusSample()
    {
        PlayerSettings.SetScriptingBackend(NamedBuildTarget.Android, ScriptingImplementation.IL2CPP);
        PlayerSettings.Android.targetArchitectures = AndroidArchitecture.ARM64;

        //Set runWithoutFocus to true
        PlayerSettings.Android.runWithoutFocus = true;

        BuildPlayerOptions options = new BuildPlayerOptions();
        options.scenes = new[] { "Assets/Scenes/SampleScene.unity" };
        options.locationPathName = "Build/AndroidBuild.apk";
        options.target = BuildTarget.Android;
        options.targetGroup = BuildTargetGroup.Android;
        BuildPipeline.BuildPlayer(options);
    }
}
```
