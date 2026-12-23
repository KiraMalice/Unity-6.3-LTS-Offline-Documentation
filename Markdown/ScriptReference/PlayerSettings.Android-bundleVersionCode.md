---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.Android-bundleVersionCode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.Android-bundleVersionCode.html"
source_sha256: dc0ccb25c15de49ca79fe7da9cc0894386be695fc08af61545aef6bc1aa0ad3e
---

# [PlayerSettings.Android](PlayerSettings.Android.md).bundleVersionCode

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static int bundleVersionCode;
```

### Description

Android bundle version code.

Should be less than 100000 for [buildApkPerCpuArchitecture](PlayerSettings.Android-buildApkPerCpuArchitecture.md) to generate valid version codes.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Build;

public class BundleVersionCodeExample : MonoBehaviour
{
    [MenuItem("Build/Android Bundle Version Code Example")]
    public static void IncrementingBundleVersionExample()
    {
        PlayerSettings.SetScriptingBackend(NamedBuildTarget.Android, ScriptingImplementation.IL2CPP);
        PlayerSettings.Android.targetArchitectures = AndroidArchitecture.ARM64;

        PlayerSettings.Android.bundleVersionCode++;

        BuildPlayerOptions options = new BuildPlayerOptions();
        options.scenes = new[] { "Assets/Scenes/SampleScene.unity" };
        options.locationPathName = "Builds/AndroidBuild.apk";
        options.target = BuildTarget.Android;
        options.targetGroup = BuildTargetGroup.Android;

        BuildPipeline.BuildPlayer(options);
    }
}
```
