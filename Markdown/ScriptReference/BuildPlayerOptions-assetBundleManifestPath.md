---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuildPlayerOptions-assetBundleManifestPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuildPlayerOptions-assetBundleManifestPath.html"
source_sha256: 27eab626139dd83da2d868fe4fcb145c7c2004ca1274275f406ed24ce0f3e987
---

# [BuildPlayerOptions](BuildPlayerOptions.md).assetBundleManifestPath

## Declaration

```csharp
public string assetBundleManifestPath;
```

### Description

The path to an manifest file describing all of the asset bundles used in the build (optional).

When you call [BuildPipeline.BuildAssetBundles](BuildPipeline.BuildAssetBundles.md) to create your AssetBundles, Unity will also generate a manifest file with a filename matching the parent directory name and ".manifest" as its extension.
You can assign the path to this manifest file to `assetBundleManifestPath` to ensure that a player build does not strip any types used in the AssetBundles that you built.  
  
You do not need to set this property when you use `link.xml` files, or if you generate AssetBundles using the [Addressables](https://docs.unity3d.com/Packages/com.unity.addressables@latest) package.  
  
See [Managed code stripping](../Manual/ManagedCodeStripping.md) for more information about code stripping.
