---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.IPreprocessBuildWithContext.OnPreprocessBuild.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.IPreprocessBuildWithContext.OnPreprocessBuild.html"
source_sha256: 69f398eb4f16509526ed5e97f4f954ca04c09d73d8a98ac7906a98eb09bf17f9
---

# [IPreprocessBuildWithContext](Build.IPreprocessBuildWithContext.md).OnPreprocessBuild

## Declaration

```csharp
public void OnPreprocessBuild(Build.BuildCallbackContext ctx);
```

### Parameters

| Parameter | Description |
| --- | --- |
| ctx | A context containing information about the build, such as its build report. |

### Description

Implement this method to receive a callback before the build is started.

This callback is invoked during Player builds and AssetBundle builds.   
   
Additional resources: [IPostprocessBuildWithContext](Build.IPostprocessBuildWithContext.md), [BuildPlayerProcessor](Build.BuildPlayerProcessor.md), [BuildPipeline.BuildPlayer](BuildPipeline.BuildPlayer.md), [BuildPipeline.BuildAssetBundles](BuildPipeline.BuildAssetBundles.md).

```csharp
using UnityEditor;
using UnityEditor.Build;
using UnityEngine;
using UnityEditor.Build.Reporting;

class MyCustomBuildProcessor : IPreprocessBuildWithContext
{
    public int callbackOrder { get { return 0; } }
    public void OnPreprocessBuild(BuildCallbackContext ctx)
    {
        if (ctx.IsContentOnlyBuild)
            Debug.Log("AssetBundle build: MyCustomBuildProcessor.OnPreprocessBuild for target " + ctx.Report.summary.platform + " at path " + ctx.Report.summary.outputPath);
        else if (ctx.IsPlayerBuild)
            Debug.Log("Player build: MyCustomBuildProcessor.OnPreprocessBuild for target " + ctx.Report.summary.platform + " at path " + ctx.Report.summary.outputPath);
    }
}
```
