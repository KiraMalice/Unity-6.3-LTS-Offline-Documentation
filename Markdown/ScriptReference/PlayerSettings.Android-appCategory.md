---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.Android-appCategory.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.Android-appCategory.html"
source_sha256: 6f92c7b857a99f83c967b448c8fdd9738d6578f9d2b60053b7f851c26a47005d
---

# [PlayerSettings.Android](PlayerSettings.Android.md).appCategory

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static string appCategory;
```

### Description

Specify the category for your application that best represents its primary functionality.

Refer to the [Android documentation](https://developer.android.com/guide/topics/manifest/application-element#appCategory) for the available category options.  
  
**Notes:**

- For new projects, this property is enabled and set to **Game** by default.
- For existing projects with `PlayerSettings.Android.androidIsGame` set to false, this property remains disabled.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Build;

public class AppCategorySample : MonoBehaviour
{
    [MenuItem("Build/AppCategory Sample")]
    public static void BuildAndroidAppCategorySample()
    {
        PlayerSettings.SetScriptingBackend(NamedBuildTarget.Android, ScriptingImplementation.IL2CPP);
        PlayerSettings.Android.targetArchitectures = AndroidArchitecture.ARM64;

        //Set App Category value to game
        PlayerSettings.Android.appCategory = "game";

        BuildPlayerOptions options = new BuildPlayerOptions();
        options.scenes = new[] { "Assets/Scenes/SampleScene.unity" };
        options.locationPathName = "Build/AndroidBuild.apk";
        options.target = BuildTarget.Android;
        options.targetGroup = BuildTargetGroup.Android;
        BuildPipeline.BuildPlayer(options);
    }
}
```
