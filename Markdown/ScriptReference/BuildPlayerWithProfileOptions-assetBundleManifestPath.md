---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuildPlayerWithProfileOptions-assetBundleManifestPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuildPlayerWithProfileOptions-assetBundleManifestPath.html"
source_sha256: 30080da869f7125ca0009e77c829c0c766be87e4e94477410d7bd72975554ef9
---

# [BuildPlayerWithProfileOptions](BuildPlayerWithProfileOptions.md).assetBundleManifestPath

## Declaration

```csharp
public string assetBundleManifestPath;
```

### Description

The path to a manifest file describing all the AssetBundles used in the build (optional).

When you call [BuildPipeline.BuildAssetBundles](BuildPipeline.BuildAssetBundles.md) to create your AssetBundles, Unity will also generate a .manifest file with a file name matching the parent directory.
You can assign the path to this manifest file to `assetBundleManifestPath` to ensure that a player build doesn't strip any types used in your AssetBundles.  
  
You don't need to set this property when using `link.xml` files, or when generating AssetBundles using the [Addressables](https://docs.unity3d.com/Packages/com.unity.addressables@latest) package.  
  
For more information about code stripping, refer to [Managed code stripping](../Manual/ManagedCodeStripping.md).
