---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.Android-splitApplicationBinary.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.Android-splitApplicationBinary.html"
source_sha256: e4a007a9273885c6340286d8448a5ac0c2145928597ccdf5ed4625c5d56caa11
---

# [PlayerSettings.Android](PlayerSettings.Android.md).splitApplicationBinary

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool splitApplicationBinary;
```

### Description

Split application binary into modules.

When enabled, Unity splits up the player executable and data into modules:  
  
**APK**: Generates an APK that consists only of the executable (Java and Native) code (~10MB), and the data for the first scene. Unity serializes the application data separately in an APK Expansion File (.obb). For more information, refer to [APK expansion files](../Manual/android-OBBsupport.md).  
  
**AAB**: Generates an AAB that contains a base module and one or more asset packs. The base module contains the executable (Java and Native) code (~10MB), and the data for the first scene. Asset packs contain the rest of the application data. For more information, refer to [Asset packs in Unity](../Manual/android-asset-packs-in-unity.md).

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Build;

public class SplitApplicationBinarySample : MonoBehaviour
{
    [MenuItem("Build/Split Application Binary Sample")]
    public static void BuildSplitApplicationBinarySample()
    {
        PlayerSettings.SetScriptingBackend(NamedBuildTarget.Android, ScriptingImplementation.IL2CPP);
        PlayerSettings.Android.targetArchitectures = AndroidArchitecture.ARM64;

        //Set splitApplicationBinary to true
        PlayerSettings.Android.splitApplicationBinary = true;

        BuildPlayerOptions options = new BuildPlayerOptions();
        options.scenes = new[] { "Assets/Scenes/SampleScene.unity" };
        options.locationPathName = "Build/AndroidBuild.apk";
        options.target = BuildTarget.Android;
        options.targetGroup = BuildTargetGroup.Android;
        BuildPipeline.BuildPlayer(options);
    }
}
```
