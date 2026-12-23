---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.BuildPipelineContext.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.BuildPipelineContext.html"
source_sha256: 3c17f966612dbb7adf44cb6295e68f9a1516847052500f9ff19eb652ae9c49b7
---

# BuildPipelineContext

class in
UnityEditor.Build

## Declaration

```csharp

```

### Description

Defines the build context for IProcessSceneWithReport during a build event.

This class contains static methods for declaring additional scene dependencies for the build system. These dependencies are used to trigger scene rebuilds in cases where dependencies are not explicit in the scene itself.  
  
 For example, if the implementation of [IProcessSceneWithReport](Build.IProcessSceneWithReport.md) loads an Asset programmatically then [BuildPipelineContext.DependOnAsset](Build.BuildPipelineContext.DependOnAsset.md) should be called, unless the same Asset is also referenced by the Scene.
Then, if the Asset is changed and the build run again, Unity will retrigger the callback and save the latest scene state instead of reusing an out-of-date cached result.  
  
 Dependency tracking is currently only required when EditorBuildSettings.UseParallelAssetBundleBuilding is true, for calls to [BuildPipeline.BuildAssetBundles](BuildPipeline.BuildAssetBundles.md). It does not currently apply to [BuildPipeline.BuildPlayer](BuildPipeline.BuildPlayer.md).  
  
 Additional resources: [AssetDatabase.LoadAssetAtPath](AssetDatabase.LoadAssetAtPath.md)

### Static Methods

| Method | Description |
| --- | --- |
| [DependOnAsset](Build.BuildPipelineContext.DependOnAsset.md) | Allows you to specify that a Scene depends on contents of an asset directly provided. |
| [DependOnPath](Build.BuildPipelineContext.DependOnPath.md) | Allows you to specify that a Scene depends on contents of a source asset at the provided path. |
