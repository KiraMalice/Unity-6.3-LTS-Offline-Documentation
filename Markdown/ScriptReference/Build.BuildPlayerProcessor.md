---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.BuildPlayerProcessor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.BuildPlayerProcessor.html"
source_sha256: 9e4503af6307a9aa4f1ec0dd4e91d44ad5864fd4026eabbb1b3520af9ff854b5
---

# BuildPlayerProcessor

class in
UnityEditor.Build

  

Implements interfaces:[IOrderedCallback](Build.IOrderedCallback.md)

## Declaration

```csharp

```

### Description

Extend BuildPlayerProcessor to receive callbacks during a Player build.

Add files and perform custom setup before the build starts. For more information, refer to [Use build callbacks](../Manual/build-callbacks.md).
Additional resources: [IFilterBuildAssemblies](Build.IFilterBuildAssemblies.md), [IPostBuildPlayerScriptDLLs](Build.IPostBuildPlayerScriptDLLs.md), [IUnityLinkerProcessor](Build.IUnityLinkerProcessor.md), [IPreprocessBuildWithContext](Build.IPreprocessBuildWithContext.md), [IPostprocessBuildWithContext](Build.IPostprocessBuildWithContext.md).

### Properties

| Property | Description |
| --- | --- |
| [callbackOrder](Build.BuildPlayerProcessor-callbackOrder.md) | Returns the relative callback order for callbacks. Callbacks with lower values are called before ones with higher values. |

### Public Methods

| Method | Description |
| --- | --- |
| [PrepareForBuild](Build.BuildPlayerProcessor.PrepareForBuild.md) | Implement this function to receive a callback before a Player build starts. |
