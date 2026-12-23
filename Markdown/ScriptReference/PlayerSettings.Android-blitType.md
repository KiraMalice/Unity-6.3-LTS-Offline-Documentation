---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.Android-blitType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.Android-blitType.html"
source_sha256: d7a2fe5d04a47f8d74aece4c45f7a784a31f132b55132ef8ae029d27c2202ddb
---

# [PlayerSettings.Android](PlayerSettings.Android.md).blitType

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static AndroidBlitType blitType;
```

### Description

Choose how content is drawn to the screen.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Build;

public class BlitTypeSample : MonoBehaviour
{
    [MenuItem("Build/BlitType Sample")]
    public static void BuildBlitTypeSample()
    {
        PlayerSettings.SetScriptingBackend(NamedBuildTarget.Android, ScriptingImplementation.IL2CPP);
        PlayerSettings.Android.targetArchitectures = AndroidArchitecture.ARM64;

        //Android blitType can be set to: Always, Auto, Never
        PlayerSettings.Android.blitType = AndroidBlitType.Always;
        
        BuildPlayerOptions options = new BuildPlayerOptions();
        options.scenes = new[] { "Assets/Scenes/SampleScene.unity" };
        options.locationPathName = "Build/AndroidBuild.apk";
        options.target = BuildTarget.Android;
        options.targetGroup = BuildTargetGroup.Android;
        BuildPipeline.BuildPlayer(options);
    }
}
```
