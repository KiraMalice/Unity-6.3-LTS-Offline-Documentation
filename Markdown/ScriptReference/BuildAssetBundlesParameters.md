---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuildAssetBundlesParameters.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuildAssetBundlesParameters.html"
source_sha256: f58edd32d899912b9a87a6ed01a31ba047f6dcd6d309ffcd16cba443aaeb62e2
---

# BuildAssetBundlesParameters

struct in
UnityEditor

## Declaration

```csharp

```

### Description

Provide various options to control the behavior of [BuildPipeline.BuildAssetBundles](BuildPipeline.BuildAssetBundles.md).

Additional resources: [BuildPipeline](BuildPipeline.md), [EditorUserBuildSettings](EditorUserBuildSettings.md), [EditorBuildSettings](EditorBuildSettings.md), [BuildPlayerOptions](BuildPlayerOptions.md)

### Properties

| Property | Description |
| --- | --- |
| [bundleDefinitions](BuildAssetBundlesParameters-bundleDefinitions.md) | Array defining the name and contents of each AssetBundle. (optional) |
| [extraScriptingDefines](BuildAssetBundlesParameters-extraScriptingDefines.md) | User-specified preprocessor defines used while compiling assemblies during the AssetBundle build. (optional) |
| [options](BuildAssetBundlesParameters-options.md) | Flags from the BuildAssetBundleOptions enum. (optional) |
| [outputPath](BuildAssetBundlesParameters-outputPath.md) | Output path for the AssetBundles. |
| [subtarget](BuildAssetBundlesParameters-subtarget.md) | The subtarget to build. (optional) |
| [targetPlatform](BuildAssetBundlesParameters-targetPlatform.md) | The BuildTarget to build. (optional) |
