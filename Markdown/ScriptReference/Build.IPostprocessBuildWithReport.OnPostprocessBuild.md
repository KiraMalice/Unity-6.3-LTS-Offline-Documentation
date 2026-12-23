---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.IPostprocessBuildWithReport.OnPostprocessBuild.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.IPostprocessBuildWithReport.OnPostprocessBuild.html"
source_sha256: 6cb7aff237f5f0dafde0f6dbfef23944994f95f0e78033f3468e434993c060e1
---

# [IPostprocessBuildWithReport](Build.IPostprocessBuildWithReport.md).OnPostprocessBuild

## Declaration

```csharp
public void OnPostprocessBuild(Build.Reporting.BuildReport report);
```

### Parameters

| Parameter | Description |
| --- | --- |
| report | A BuildReport containing information about the build, such as the target platform and output path. |

### Description

Implement this function to receive a callback after the build is complete.

This method is replaced by [IPostprocessBuildWithContext.OnPostprocessBuild](Build.IPostprocessBuildWithContext.OnPostprocessBuild.md), which works for AssetBundle builds as well.
This callback is invoked during Player builds, but not during AssetBundle builds.
If the build stops early, due to a failure or cancellation, then the callback is not invoked.   
   
Additional resources: [BuildPipeline.BuildPlayer](BuildPipeline.BuildPlayer.md), [IPreprocessBuildWithReport](Build.IPreprocessBuildWithReport.md)

```csharp
using UnityEditor;
using UnityEditor.Build;
using UnityEditor.Build.Reporting;
using UnityEngine;

class MyCustomBuildProcessor : IPostprocessBuildWithReport
{
    public int callbackOrder { get { return 0; } }
    public void OnPostprocessBuild(BuildReport report)
    {
        Debug.Log("MyCustomBuildProcessor.OnPostprocessBuild for target " + report.summary.platform + " at path " + report.summary.outputPath);
    }
}
```
