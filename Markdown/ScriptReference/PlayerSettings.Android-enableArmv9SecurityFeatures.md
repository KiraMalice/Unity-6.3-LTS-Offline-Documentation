---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.Android-enableArmv9SecurityFeatures.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.Android-enableArmv9SecurityFeatures.html"
source_sha256: 8df056c6bd9fb4f7543af1da9b125a065cd56d6017511d67da31d8351f61b0e9
---

# [PlayerSettings.Android](PlayerSettings.Android.md).enableArmv9SecurityFeatures

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool enableArmv9SecurityFeatures;
```

### Description

Enable Armv9 security features, including Pointer Authentication (PAuth, PAC) and Branch Target Identification (BTI) for Arm64 builds.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Build;

public class EnableArmv9SecurityFeaturesSample : MonoBehaviour
{
    [MenuItem("Build/Enable Armv9 Security Features Sample")]
    public static void BuildEnableArmv9SecurityFeaturesSample()
    {
        PlayerSettings.SetScriptingBackend(NamedBuildTarget.Android, ScriptingImplementation.IL2CPP);
        PlayerSettings.Android.targetArchitectures = AndroidArchitecture.ARM64;
        
        //Enables Armv9SecurityFeatures
        PlayerSettings.Android.enableArmv9SecurityFeatures = true;
        
        BuildPlayerOptions options = new BuildPlayerOptions();
        options.scenes = new[] { "Assets/Scenes/SampleScene.unity" };
        options.locationPathName = "Build/AndroidBuild.apk";
        options.target = BuildTarget.Android;
        options.targetGroup = BuildTargetGroup.Android;
        BuildPipeline.BuildPlayer(options);
    }
}
```
