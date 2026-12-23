---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.IProcessSceneWithReport.OnProcessScene.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.IProcessSceneWithReport.OnProcessScene.html"
source_sha256: 88e122c650137f5e69cdef1247e74f54f2bbc9eeca29faab982af79a0426546c
---

# [IProcessSceneWithReport](Build.IProcessSceneWithReport.md).OnProcessScene

## Declaration

```csharp
public void OnProcessScene(SceneManagement.Scene scene,
Build.Reporting.BuildReport report);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scene | The current scene being processed. |
| report | A report containing information about the current build. When this callback is invoked for scene loading during Play mode, this parameter is null. |

### Description

Implement this method to receive a callback for each scene during the build.

Unity invokes this callback during Player and AssetBundle builds, and also when a scene is reloaded while entering Play mode. Use [BuildPipeline.isBuildingPlayer](BuildPipeline-isBuildingPlayer.md) to determine in which context the callback is called.  
  
 This callback supports editing the provided scene to prepare it for a Player build or entering Play mode, and reading assets. For example, you can add or remove references to project assets in that scene.  
  
 This callback doesn't support modifying the state of other assets. Use it to modify only the provided scene.  
  
 Keep implementations deterministic. Avoid random values, timestamps, or external changing data sources. For more information, refer to  [Deterministic builds](../Manual/build-deterministic-builds.md).  
  
 Apply [BuildCallbackVersionAttribute](Build.BuildCallbackVersionAttribute.md) to callback types and increment the version whenever the callback logic changes to help Unity invalidate cached scene processing results when needed.  
  
 For more information about build callbacks, refer to [Use build callbacks](../Manual/build-callbacks.md).

```csharp
using UnityEditor;
using UnityEditor.Build;
using UnityEditor.Build.Reporting;
using UnityEngine;

[BuildCallbackVersion(1)]
class MyCustomBuildProcessor : IProcessSceneWithReport
{
    public int callbackOrder { get { return 0; } }
    public void OnProcessScene(UnityEngine.SceneManagement.Scene scene, BuildReport report)
    {
        Debug.Log("MyCustomBuildProcessor.OnProcessScene " + scene.name);
    }
}
```
