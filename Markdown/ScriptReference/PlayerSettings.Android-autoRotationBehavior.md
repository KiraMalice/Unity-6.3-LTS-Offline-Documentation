---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.Android-autoRotationBehavior.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.Android-autoRotationBehavior.html"
source_sha256: c23791fee301d0aedfacde6da27d87fb48b2f06bdd97587b6185db6c42984b8a
---

# [PlayerSettings.Android](PlayerSettings.Android.md).autoRotationBehavior

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static AndroidAutoRotationBehavior autoRotationBehavior;
```

### Description

Indicate whether your application window rotates based on device orientation settings (User) or device orientation sensor (Sensor), when default orientation is Auto Rotation.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Build;

public class AutoRotationBehaviorSample : MonoBehaviour
{
    [MenuItem("Build/AutoRotationBehavior Sample")]
    public static void BuildAutoRotationBehaviorSample()
    {
        PlayerSettings.SetScriptingBackend(NamedBuildTarget.Android, ScriptingImplementation.IL2CPP);

        PlayerSettings.Android.targetArchitectures = AndroidArchitecture.ARM64;
        
        //Set autoRotation behavior value to user
        PlayerSettings.Android.autoRotationBehavior = AndroidAutoRotationBehavior.User;
        
        BuildPlayerOptions options = new BuildPlayerOptions();
        options.scenes = new[] { "Assets/Scenes/SampleScene.unity" };
        options.locationPathName = "Build/AndroidBuild.apk";
        options.target = BuildTarget.Android;
        options.targetGroup = BuildTargetGroup.Android;
        BuildPipeline.BuildPlayer(options);
    }
}
```
