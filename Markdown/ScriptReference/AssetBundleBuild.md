---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetBundleBuild.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetBundleBuild.html"
source_sha256: f4db09f3703401c1e246b45ccc278a6d221006e40e43f6fbe10a08230e8182a5
---

# AssetBundleBuild

struct in
UnityEditor

## Declaration

```csharp

```

### Description

AssetBundle building map entry.

This structure is used with [BuildPipeline.BuildAssetBundles](BuildPipeline.BuildAssetBundles.md) to specify the name of a bundle and the names of the assets that it will contain. The array of AssetBundleBuild elements that is passed to the function is known as the "building map" and serves as an alternative to specifying the contents of bundles from the editor.  
  
Additional resources: [BuildPipeline.BuildAssetBundles](BuildPipeline.BuildAssetBundles.md).

### Properties

| Property | Description |
| --- | --- |
| [addressableNames](AssetBundleBuild-addressableNames.md) | Addressable name used to load an asset. |
| [assetBundleName](AssetBundleBuild-assetBundleName.md) | AssetBundle name. |
| [assetBundleVariant](AssetBundleBuild-assetBundleVariant.md) | AssetBundle variant. |
| [assetNames](AssetBundleBuild-assetNames.md) | Asset names which belong to the given AssetBundle. |
