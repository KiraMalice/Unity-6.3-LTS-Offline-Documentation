---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.IPostprocessBuildWithContext.OnPostprocessBuild.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.IPostprocessBuildWithContext.OnPostprocessBuild.html"
source_sha256: 444983f98d666fac0dcb22c4c7127e77819c1a562397b7d85b675693d88656d3
---

# [IPostprocessBuildWithContext](Build.IPostprocessBuildWithContext.md).OnPostprocessBuild

## Declaration

```csharp
public void OnPostprocessBuild(Build.BuildCallbackContext ctx);
```

### Parameters

| Parameter | Description |
| --- | --- |
| ctx | A context containing information about the build, such as its build report. |

### Description

Implement this function to receive a callback after the build is complete.

This callback is invoked during Player builds or AssetBundle builds.
This callback is invoked even when the build stops early due to a failure or cancellation. However it will not be invoked if initial validation checks prevent the build from starting.   
   
Additional resources: [BuildPipeline.BuildPlayer](BuildPipeline.BuildPlayer.md), [BuildPipeline.BuildAssetBundles](BuildPipeline.BuildAssetBundles.md), [IPreprocessBuildWithContext](Build.IPreprocessBuildWithContext.md)

```csharp
using UnityEditor;
using UnityEditor.Build;
using UnityEngine;
using UnityEditor.Build.Reporting;

class MyCustomBuildProcessor : IPostprocessBuildWithContext
{
    public int callbackOrder { get { return 0; } }
    public void OnPostprocessBuild(BuildCallbackContext ctx)
    {
        if (ctx.IsContentOnlyBuild)
            Debug.Log("AssetBundle build: MyCustomBuildProcessor.OnPostprocessBuild for target " + ctx.Report.summary.platform + " at path " + ctx.Report.summary.outputPath);
        else if (ctx.IsPlayerBuild)
            Debug.Log("Player build: MyCustomBuildProcessor.OnPostprocessBuild for target " + ctx.Report.summary.platform + " at path " + ctx.Report.summary.outputPath);
    }
}
```
