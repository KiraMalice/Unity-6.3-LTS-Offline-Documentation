---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuildAssetBundlesParameters-bundleDefinitions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuildAssetBundlesParameters-bundleDefinitions.html"
source_sha256: 7efbc90a800243861663001ac22026eff5e78222810c25538b5cff87f67816c6
---

# [BuildAssetBundlesParameters](BuildAssetBundlesParameters.md).bundleDefinitions

## Declaration

```csharp
public AssetBundleBuild[] bundleDefinitions;
```

### Description

Array defining the name and contents of each AssetBundle. (optional)

An array of [AssetBundleBuild](AssetBundleBuild.md) structs that define the names and contents of each AssetBundle, e.g. the "Build Map".
When provided Unity builds only the AssetBundles as specified, and ignores any AssetBundle assignments that had been made in the Editor user interface.
This approach makes it convenient to programmatically define AssetBundle contents or to perform builds with different content within the same project.  
  
 This field can be left unassigned, e.g. null, in which case [BuildPipeline.BuildAssetBundles](BuildPipeline.BuildAssetBundles.md) uses the AssetBundle assignments
made in the Editor to determine the AssetBundles and their contents. Those assignments are stored in the AssetDatabase and in the .meta
files and can also be accessed programmatically, see [AssetImporter.assetBundleName](AssetImporter-assetBundleName.md), [AssetDatabase.GetAssetPathsFromAssetBundle](AssetDatabase.GetAssetPathsFromAssetBundle.md) and [AssetDatabase.GetImplicitAssetBundleName](AssetDatabase.GetImplicitAssetBundleName.md).
