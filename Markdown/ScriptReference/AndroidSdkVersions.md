---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidSdkVersions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidSdkVersions.html"
source_sha256: cb96efb42452b0aa28ef48c1e5961d7faec83a247c1bfae6474989205d272988
---

# AndroidSdkVersions

enumeration

## Declaration

```csharp

```

### Description

The Android API levels to specify in scripts.

**Note**: The lowest API level listed here strictly corresponds to the lowest supported API level. However, do not use these values to determine the highest supported API level.  
  
The following code example demonstrates how you can set the target API level using this enum.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Build;

public class AndroidSdkVersionSample : MonoBehaviour
{
    [MenuItem("Build/AndroidSdkVersion Sample")]
    public static void BuildAndroidSdkVersionSample()
    {
        PlayerSettings.SetScriptingBackend(NamedBuildTarget.Android, ScriptingImplementation.IL2CPP);
        PlayerSettings.Android.targetArchitectures = AndroidArchitecture.ARM64;

        // Set the targetSdkversion to API level 36 using AndroidSdkVersions enum
        PlayerSettings.Android.targetSdkVersion = AndroidSdkVersions.AndroidApiLevel36;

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
| [AndroidApiLevelAuto](AndroidSdkVersions.AndroidApiLevelAuto.md) | Sets the target API level automatically, according to the latest installed SDK on your computer. |
| [AndroidApiLevel25](AndroidSdkVersions.AndroidApiLevel25.md) | Android 7.1, API level 25. |
| [AndroidApiLevel26](AndroidSdkVersions.AndroidApiLevel26.md) | Android 8.0, API level 26. |
| [AndroidApiLevel27](AndroidSdkVersions.AndroidApiLevel27.md) | Android 8.1, API level 27. |
| [AndroidApiLevel28](AndroidSdkVersions.AndroidApiLevel28.md) | Android 9, API level 28. |
| [AndroidApiLevel29](AndroidSdkVersions.AndroidApiLevel29.md) | Android 10, API level 29. |
| [AndroidApiLevel30](AndroidSdkVersions.AndroidApiLevel30.md) | Android 11, API level 30. |
| [AndroidApiLevel31](AndroidSdkVersions.AndroidApiLevel31.md) | Android 12, API level 31. |
| [AndroidApiLevel32](AndroidSdkVersions.AndroidApiLevel32.md) | Android 12L, API level 32. |
| [AndroidApiLevel33](AndroidSdkVersions.AndroidApiLevel33.md) | Android 13, API level 33. |
| [AndroidApiLevel34](AndroidSdkVersions.AndroidApiLevel34.md) | Android 14, API level 34. |
| [AndroidApiLevel35](AndroidSdkVersions.AndroidApiLevel35.md) | Android 15, API level 35. |
| [AndroidApiLevel36](AndroidSdkVersions.AndroidApiLevel36.md) | Android 16, API level 36. |
| [AndroidApiLevel37](AndroidSdkVersions.AndroidApiLevel37.md) | Android 17, API level 37. |
