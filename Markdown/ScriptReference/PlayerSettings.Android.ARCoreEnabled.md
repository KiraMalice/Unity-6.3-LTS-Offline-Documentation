---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.Android.ARCoreEnabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.Android.ARCoreEnabled.html"
source_sha256: 4cf8c8853e01f9ac5c9de950ac786b350bbcda6a9b5993522299ea0fa3de2c12
---

# [PlayerSettings.Android](PlayerSettings.Android.md).ARCoreEnabled

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool ARCoreEnabled;
```

### Description

Enable support for Google ARCore on supported devices.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Build;

public class ARCoreEnabledSample : MonoBehaviour
{ 
    [MenuItem("Build/ARCoreEnabled Sample")]
    public static void BuildARCoreEnabledSample()
    {
        PlayerSettings.SetScriptingBackend(NamedBuildTarget.Android, ScriptingImplementation.IL2CPP);
        PlayerSettings.Android.targetArchitectures = AndroidArchitecture.ARM64;
        
        //Enabling ARCore
        PlayerSettings.Android.ARCoreEnabled = true;
        
        BuildPlayerOptions options = new BuildPlayerOptions();
        options.scenes = new[] { "Assets/Scenes/SampleScene.unity" };
        options.locationPathName = "Build/AndroidBuild.apk";
        options.target = BuildTarget.Android;
        options.targetGroup = BuildTargetGroup.Android;
        BuildPipeline.BuildPlayer(options);
    }
}
```
