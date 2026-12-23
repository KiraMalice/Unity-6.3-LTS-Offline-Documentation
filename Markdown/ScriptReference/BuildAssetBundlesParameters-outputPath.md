---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuildAssetBundlesParameters-outputPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuildAssetBundlesParameters-outputPath.html"
source_sha256: ac3b982abf1959abbc87b33f09cf793b85c2e3cd911cb7a97eeea4418f5db82a
---

# [BuildAssetBundlesParameters](BuildAssetBundlesParameters.md).outputPath

## Declaration

```csharp
public string outputPath;
```

### Description

Output path for the AssetBundles.

This can be an absolute path, or a path relative to the current project. This folder is not created automatically and [BuildPipeline.BuildAssetBundles](BuildPipeline.BuildAssetBundles.md) fails if it doesn't already exist.
