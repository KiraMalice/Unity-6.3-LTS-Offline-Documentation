---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidPreferredInstallLocation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidPreferredInstallLocation.html"
source_sha256: fec32810322db1947b21cffce44ed36f6c70f30ca2817d37522a4416b81e106d
---

# AndroidPreferredInstallLocation

enumeration

## Declaration

```csharp

```

### Description

Options for preferred storage location for the application installation on Android devices.

These options indicate whether the application should be installed on an internal or external storage of the Android device. You can pass a value from this enum to [PlayerSettings.Android.preferredInstallLocation](PlayerSettings.Android-preferredInstallLocation.md).

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Build;

public class PreferredInstallLocationSample : MonoBehaviour
{
    [MenuItem("Build/Preferred Install Location Sample")]
    static void BuildPreferredInstallLocationSample()
    {
        PlayerSettings.SetScriptingBackend(NamedBuildTarget.Android, ScriptingImplementation.IL2CPP);
        PlayerSettings.Android.targetArchitectures = AndroidArchitecture.ARM64;

        // Set preferredInstallLocation to PreferExternal
        // This allows your app to be installed on external storage (SD card)
        PlayerSettings.Android.preferredInstallLocation = AndroidPreferredInstallLocation.PreferExternal;

        var options = new BuildPlayerOptions();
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
| [Auto](AndroidPreferredInstallLocation.Auto.md) | The Android OS determines the install location. The application doesn't have any preferences. |
| [PreferExternal](AndroidPreferredInstallLocation.PreferExternal.md) | Prefers application installation on external storage, if available. |
| [ForceInternal](AndroidPreferredInstallLocation.ForceInternal.md) | Forces the application to install into internal memory. |
