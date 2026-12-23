---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.Android-predictiveBackSupport.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.Android-predictiveBackSupport.html"
source_sha256: 02fc16b133c733f04bc7d23a90581b5c81704d435cc66cf9b34a4580bbecb900
---

# [PlayerSettings.Android](PlayerSettings.Android.md).predictiveBackSupport

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool predictiveBackSupport;
```

### Description

Enable to use Android's [OnBackInvokedCallback](https://developer.android.com/guide/navigation/predictive-back-gesture) for handling back events on Android 13 and above.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Build;

public class PredictiveBackSupportSample : MonoBehaviour
{
    [MenuItem("Build/Predictive Back Support Sample")]
    public static void BuildPredictiveBackSupportSample()
    {
        PlayerSettings.SetScriptingBackend(NamedBuildTarget.Android, ScriptingImplementation.IL2CPP);
        PlayerSettings.Android.targetArchitectures = AndroidArchitecture.ARM64;

        //Set predictiveBackSupport to true
        PlayerSettings.Android.predictiveBackSupport = true;

        BuildPlayerOptions options = new BuildPlayerOptions();
        options.scenes = new[] { "Assets/Scenes/SampleScene.unity" };
        options.locationPathName = "Build/AndroidBuild.apk";
        options.target = BuildTarget.Android;
        options.targetGroup = BuildTargetGroup.Android;
        BuildPipeline.BuildPlayer(options);
    }
}
```
