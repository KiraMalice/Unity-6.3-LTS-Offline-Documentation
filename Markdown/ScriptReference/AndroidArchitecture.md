---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidArchitecture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidArchitecture.html"
source_sha256: 602bbd87c8c0deec57fa0d0fd225fc862bf8dcbdb07b461afe0c451ba898ac10
---

# AndroidArchitecture

enumeration

## Declaration

```csharp

```

### Description

Android CPU architecture.

```csharp
using UnityEditor.Build;
using UnityEditor;
using UnityEngine;

public class AndroidArchitectureExample : MonoBehaviour
{
    [MenuItem("Build/Android Architectures Example")]
    public static void AndroidArchitectures()
    {
        PlayerSettings.SetScriptingBackend(NamedBuildTarget.Android, ScriptingImplementation.IL2CPP);

        //Set the targetArchitecture to ARM64 AndroidAchitecture
        PlayerSettings.Android.targetArchitectures = AndroidArchitecture.ARM64;

        BuildPlayerOptions options = new BuildPlayerOptions();
        options.scenes = new[] { "Assets/Scenes/SampleScene.unity" };
        options.locationPathName = "Builds/AndroidBuild.apk";
        options.target = BuildTarget.Android;
        options.targetGroup = BuildTargetGroup.Android;

        BuildPipeline.BuildPlayer(options);
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [None](AndroidArchitecture.None.md) | Invalid architecture. |
| [ARMv7](AndroidArchitecture.ARMv7.md) | 32-bit ARM architecture. |
| [ARM64](AndroidArchitecture.ARM64.md) | 64-bit ARM architecture. |
| [X86\_64](AndroidArchitecture.X86_64.md) | 64-bit Intel architecture. |
| [All](AndroidArchitecture.All.md) | All architectures. |
