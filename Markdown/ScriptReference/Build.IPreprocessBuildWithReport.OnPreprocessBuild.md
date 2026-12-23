---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.IPreprocessBuildWithReport.OnPreprocessBuild.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.IPreprocessBuildWithReport.OnPreprocessBuild.html"
source_sha256: 1bf31ef6742a1becd4e0260a7b3560f6163bcdcab112d654200a67189aa12598
---

# [IPreprocessBuildWithReport](Build.IPreprocessBuildWithReport.md).OnPreprocessBuild

## Declaration

```csharp
public void OnPreprocessBuild(Build.Reporting.BuildReport report);
```

### Parameters

| Parameter | Description |
| --- | --- |
| report | A report containing information about the build, such as its target platform and output path. |

### Description

Implement this method to receive a callback before the build is started.

This method is replaced by Build.IPostprocessBuildWithContext.OnPreprocessBuild, which works for AssetBundle builds as well.
This callback is invoked during Player builds, but not during AssetBundle builds.   
   
Additional resources: [IPostprocessBuildWithReport](Build.IPostprocessBuildWithReport.md), [BuildPlayerProcessor](Build.BuildPlayerProcessor.md), [BuildPipeline.BuildPlayer](BuildPipeline.BuildPlayer.md)

```csharp
using UnityEditor;
using UnityEditor.Build;
using UnityEditor.Build.Reporting;
using UnityEngine;

class MyCustomBuildProcessor : IPreprocessBuildWithReport
{
    public int callbackOrder { get { return 0; } }
    public void OnPreprocessBuild(BuildReport report)
    {
        Debug.Log("MyCustomBuildProcessor.OnPreprocessBuild for target " + report.summary.platform + " at path " + report.summary.outputPath);
    }
}
```
