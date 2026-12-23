---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.Android-renderOutsideSafeArea.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.Android-renderOutsideSafeArea.html"
source_sha256: d8fb6bc71a1ea34afbaa26a12f65ba8b532a9bd6b9a2dfd79b6b2f6f5dfb9dba
---

# [PlayerSettings.Android](PlayerSettings.Android.md).renderOutsideSafeArea

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool renderOutsideSafeArea;
```

### Description

Extends rendering layout into display cutout area, utilizing all of the available screen space.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Build;

public class RenderOutsideSafeAreaSample : MonoBehaviour
{
    [MenuItem("Build/Render Outside Safe Area Sample")]
    public static void BuildRenderOutsideSafeAreaSample()
    {
        PlayerSettings.SetScriptingBackend(NamedBuildTarget.Android, ScriptingImplementation.IL2CPP);
        PlayerSettings.Android.targetArchitectures = AndroidArchitecture.ARM64;

        //Disables rendering outside safe area
        PlayerSettings.Android.renderOutsideSafeArea = false;

        BuildPlayerOptions options = new BuildPlayerOptions();
        options.scenes = new[] { "Assets/Scenes/SampleScene.unity" };
        options.locationPathName = "Build/AndroidBuild.apk";
        options.target = BuildTarget.Android;
        options.targetGroup = BuildTargetGroup.Android;
        BuildPipeline.BuildPlayer(options);
    }
}
```
