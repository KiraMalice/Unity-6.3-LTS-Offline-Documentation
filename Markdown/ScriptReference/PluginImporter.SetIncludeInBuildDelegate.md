---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PluginImporter.SetIncludeInBuildDelegate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PluginImporter.SetIncludeInBuildDelegate.html"
source_sha256: afa53fff4022adf307f99fff516ebf489946bdcbb27fe3f0f0f70aa63600e066
---

# [PluginImporter](PluginImporter.md).SetIncludeInBuildDelegate

## Declaration

```csharp
public void SetIncludeInBuildDelegate(PluginImporter.IncludeInBuildDelegate includeInBuildDelegate);
```

### Description

Sets the delegate function to be called by ShouldIncludeInBuild.

The delegate is called by [PluginImporter.ShouldIncludeInBuild](PluginImporter.ShouldIncludeInBuild.md) and returns true if the plugin is to be included in the build, and false otherwise.  
  
 **Important**: The build pipeline supports `SetIncludeInBuildDelegate` both for builds triggered from the Editor UI and those made from code with the [BuildPipeline](BuildPipeline.md) APIs. However, take extra care when building from scripts with [BuildPipeline](BuildPipeline.md) to make sure your build code is running in the right context. Script-based builds can encounter problems if they're running for a different build target than the currently active one. When building from a script, Unity can't recompile and reload assemblies to match the script's target, so the build script continues to run for the active target. If `SetIncludeInBuildDelegate` appears not to work in your build scripts, double-check that the delegate is being set early enough and on the right PluginImporter instance. Also make sure that any platform-specific, conditionally-compiled code is being executed as expected in the current context. For more information, refer to [Create a custom build script](../Manual/build-script-build.md).
