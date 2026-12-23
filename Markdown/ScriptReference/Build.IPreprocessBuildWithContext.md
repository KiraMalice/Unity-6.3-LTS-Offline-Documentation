---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.IPreprocessBuildWithContext.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.IPreprocessBuildWithContext.html"
source_sha256: 8f5855100a3bec912368736ee6f0d18c9410ba18bf95028e32a79c64a525a662
---

# IPreprocessBuildWithContext

interface in
UnityEditor.Build

  

Implements interfaces:[IOrderedCallback](Build.IOrderedCallback.md)

## Declaration

```csharp

```

### Description

Implement this interface to execute code at the start of the Player build or AssetBundle build process.

At the start of a Player build or AssetBundle build, Unity uses the [IOrderedCallback.callbackOrder](Build.IOrderedCallback-callbackOrder.md) property on each implementation to determine the order in which to invoke the callbacks.  
  
This callback can be useful for automated tasks and ensuring your build environment is correctly configured.  
  
You can't invoke an additional build from inside this callback. To invoke an AssetBundle build at the start of a Player build use [BuildPlayerProcessor.PrepareForBuild](Build.BuildPlayerProcessor.PrepareForBuild.md) instead.  
  
Example usages include:

- For validation checks, e.g. confirming required build settings, environmental variables, content or other project-specific conditions. When possible you can automatically fix problems by changing settings. Or you can fail the build, by throwing a BuildFailedException along with a clear error message.
- To make sure required Assets are included in the build. See [PlayerSettings.SetPreloadedAssets](PlayerSettings.SetPreloadedAssets.md).
- To generate version numbers, change logs, link.xml files or other content that should be regenerated prior to each Player build or AssetBundle build.
- For logging, reporting or sending analytics.

Build callbacks are a powerful feature, but when you implement them, it's important to maintain deterministic build outputs. For more information, refer to [Use build callbacks](../Manual/build-callbacks.md).  
  
The result of a build should be predictable and reproducible, based on the project's content, the Unity version, and installed packages.
Introducing environment-specific behavior, external dependencies, randomness, or other non-deterministic elements can lead to outcomes
that are challenging to debug or reproduce. This unpredictability might compromise the efficiency and accuracy of incremental builds or incremental upgrades.  
  
The main difference between this interface and [IPreprocessBuildWithReport](Build.IPreprocessBuildWithReport.md) or Build.IPreprocessBuild is that this callback gets called on AssetBundle builds and Player builds.  
  
Additional resources: [BuildPlayerProcessor.PrepareForBuild](Build.BuildPlayerProcessor.PrepareForBuild.md), [IPostprocessBuildWithContext](Build.IPostprocessBuildWithContext.md), [BuildPlayerProcessor](Build.BuildPlayerProcessor.md), [BuildPipeline.BuildPlayer](BuildPipeline.BuildPlayer.md), [BuildPipeline.BuildAssetBundles](BuildPipeline.BuildAssetBundles.md).

```csharp
using System;
using UnityEditor.Build;

class BuildScheduleEnforcer : IPreprocessBuildWithContext
{
    public int callbackOrder { get { return 100; } }
    public void OnPreprocessBuild(BuildCallbackContext ctx)
    {
        if (DateTime.Now.DayOfWeek == DayOfWeek.Thursday)
            // Force the build to fail. This message will appear in the console and Editor log.
            throw new BuildFailedException("No builds are allowed on Thursdays");
    }
}
```

### Public Methods

| Method | Description |
| --- | --- |
| [OnPreprocessBuild](Build.IPreprocessBuildWithContext.OnPreprocessBuild.md) | Implement this method to receive a callback before the build is started. |
