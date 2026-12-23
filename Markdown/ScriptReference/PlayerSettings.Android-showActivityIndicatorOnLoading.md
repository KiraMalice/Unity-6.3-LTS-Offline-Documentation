---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.Android-showActivityIndicatorOnLoading.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.Android-showActivityIndicatorOnLoading.html"
source_sha256: 68872bae95a621a8964a77a3341a0be8fedb0ec5a9a8aebe83ce8aca9ac1b7e1
---

# [PlayerSettings.Android](PlayerSettings.Android.md).showActivityIndicatorOnLoading

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static AndroidShowActivityIndicatorOnLoading showActivityIndicatorOnLoading;
```

### Description

Application should show ActivityIndicator when loading.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Build;

public class ShowActivityIndicatorOnLoadingSample : MonoBehaviour
{
    [MenuItem("Build/Show Activity Indicator On Loading Sample")]
    public static void BuildShowActivityIndicatorOnLoadingSample()
    {
        PlayerSettings.SetScriptingBackend(NamedBuildTarget.Android, ScriptingImplementation.IL2CPP);
        PlayerSettings.Android.targetArchitectures = AndroidArchitecture.ARM64;

        //Set showActivityindicatorOnLoading to Large
        PlayerSettings.Android.showActivityIndicatorOnLoading = AndroidShowActivityIndicatorOnLoading.Large;

        BuildPlayerOptions options = new BuildPlayerOptions();
        options.scenes = new[] { "Assets/Scenes/SampleScene.unity" };
        options.locationPathName = "Build/AndroidBuild.apk";
        options.target = BuildTarget.Android;
        options.targetGroup = BuildTargetGroup.Android;
        BuildPipeline.BuildPlayer(options);
    }
}
```
