---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidAutoRotationBehavior.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidAutoRotationBehavior.html"
source_sha256: b84e08dffd38bcec2d7f3d2d1379b5bccf4a2513e6b30ca69641bf1050f5f483
---

# AndroidAutoRotationBehavior

enumeration

## Declaration

```csharp

```

### Description

Options to control the application window orientation when **Default orientation** is set to **Auto rotation**.

```csharp
using UnityEditor;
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
        
        // Set autoRotation behavior to a value from AndroidAutoRotationBehavior enum
        // Replace with Sensor if needed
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

### Properties

| Property | Description |
| --- | --- |
| [User](AndroidAutoRotationBehavior.User.md) | Application window rotates based on the device’s auto rotate orientation settings. |
| [Sensor](AndroidAutoRotationBehavior.Sensor.md) | Application window rotates based on the device’s orientation sensor. |
