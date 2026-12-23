---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.IPostBuildPlayerScriptDLLs.OnPostBuildPlayerScriptDLLs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.IPostBuildPlayerScriptDLLs.OnPostBuildPlayerScriptDLLs.html"
source_sha256: 4a8c29adc6007fcd99d2379810e5f8285b0fa32cd867f4e5aa287058be57435b
---

# [IPostBuildPlayerScriptDLLs](Build.IPostBuildPlayerScriptDLLs.md).OnPostBuildPlayerScriptDLLs

## Declaration

```csharp
public void OnPostBuildPlayerScriptDLLs(Build.Reporting.BuildReport report);
```

### Parameters

| Parameter | Description |
| --- | --- |
| report | A report containing information about the build, such as its target platform and output path. |

### Description

Implement this interface to receive a callback just after the player scripts have been compiled.

You can implement this if you need to read or patch managed Assemblies for players being built. To retrieve assembly locations, call [GetFiles](Build.Reporting.BuildReport.GetFiles.md) on the [BuildReport](Build.Reporting.BuildReport.md) provided as the `report` parameter, [BuildFile.path](Build.Reporting.BuildFile-path.md) property from the returned [BuildFile](Build.Reporting.BuildFile.md). Note that implementing this callback will cause builds to run slower, as assemblies need to be copied to an intermediate location, and is not recommended for best performance.  
  
Additional resources: [BuildPlayerProcessor](Build.BuildPlayerProcessor.md), [IFilterBuildAssemblies](Build.IFilterBuildAssemblies.md), [IUnityLinkerProcessor](Build.IUnityLinkerProcessor.md), [IPreprocessBuildWithContext](Build.IPreprocessBuildWithContext.md)

```csharp
using UnityEditor;
using UnityEditor.Build;
using UnityEditor.Build.Reporting;
using UnityEngine;

class MyCustomBuildProcessor : IPostBuildPlayerScriptDLLs
{
    public int callbackOrder { get { return 0; } }
    public void OnPostBuildPlayerScriptDLLs(BuildReport report)
    {
        Debug.Log("MyCustomBuildProcessor.OnPostBuildPlayerScriptDLLs for target " + report.summary.platform + " at path " + report.summary.outputPath);
    }
}
```
