---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.Android-disableDepthAndStencilBuffers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.Android-disableDepthAndStencilBuffers.html"
source_sha256: 31fb30657b2218a998b04a108ef4b62da94e7cd0e40f6c71dc1cfd09ec536802
---

# [PlayerSettings.Android](PlayerSettings.Android.md).disableDepthAndStencilBuffers

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool disableDepthAndStencilBuffers;
```

### Description

Disable Depth and Stencil Buffers.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Build;

public class DisableDepthAndStencilBuffersSample : MonoBehaviour
{
    [MenuItem("Build/DisableDepthAndStencilBuffers Sample")]
    public static void BuildDisableDepthAndStencilBuffersSample()
    {
        PlayerSettings.SetScriptingBackend(NamedBuildTarget.Android, ScriptingImplementation.IL2CPP);
        PlayerSettings.Android.targetArchitectures = AndroidArchitecture.ARM64;
        
        //Set disableDepthAndStencilBuffers value to true
        PlayerSettings.Android.disableDepthAndStencilBuffers = true;
        
        BuildPlayerOptions options = new BuildPlayerOptions();
        options.scenes = new[] { "Assets/Scenes/SampleScene.unity" };
        options.locationPathName = "Build/AndroidBuild.apk";
        options.target = BuildTarget.Android;
        options.targetGroup = BuildTargetGroup.Android;
        BuildPipeline.BuildPlayer(options);
    }
}
```
