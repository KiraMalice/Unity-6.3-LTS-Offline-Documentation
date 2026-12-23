---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Content.ContentBuildInterface.GenerateAssetBundleBuilds.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Content.ContentBuildInterface.GenerateAssetBundleBuilds.html"
source_sha256: a6c4d65ea898a81174f8eba62ff32dcd505868ac2bb5b1d6a3348b498634a7ba
---

# [ContentBuildInterface](Build.Content.ContentBuildInterface.md).GenerateAssetBundleBuilds

## Declaration

```csharp
public static AssetBundleBuild[] GenerateAssetBundleBuilds();
```

### Description

Returns an array of AssetBundleBuild structs that detail the current AssetBundle layout, as set through the Inspector and stored in the AssetDatabase.

This API does not generate a build, instead it is a convenient function to populate the build definition into the format expected by some signatures of [BuildPipeline.BuildAssetBundles](BuildPipeline.BuildAssetBundles.md), or the Scriptable Build Pipeline.  
  
 Additional resources: [BuildPipeline.BuildAssetBundles](BuildPipeline.BuildAssetBundles.md), [AssetDatabase.GetAllAssetBundleNames](AssetDatabase.GetAllAssetBundleNames.md), [AssetDatabase.GetAssetPathsFromAssetBundle](AssetDatabase.GetAssetPathsFromAssetBundle.md).
