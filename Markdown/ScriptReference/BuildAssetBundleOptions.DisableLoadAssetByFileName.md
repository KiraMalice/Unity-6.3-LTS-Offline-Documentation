---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuildAssetBundleOptions.DisableLoadAssetByFileName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuildAssetBundleOptions.DisableLoadAssetByFileName.html"
source_sha256: 8f38a8cfab7a9412f55487910bd49a4db2339ea70023f90e53dc6ca4ee47a4b8
---

# [BuildAssetBundleOptions](BuildAssetBundleOptions.md).DisableLoadAssetByFileName

## Declaration

```csharp

```

### Description

Disables calling LoadAsset on Asset Bundles using only the file name.

Asset Bundles by default have three ways to look up the same asset: the full asset path, asset file name, and asset file name with extension. The full path is serialized into Asset Bundles, while the file name and file name with extension are generated when an Asset Bundle is loaded from a file.  
  
 For example, "Assets/Prefabs/Player.prefab", "Player", and "Player.prefab" are different ways to reference the same asset.  
  
 This option will set a flag on Asset Bundles to prevent creating the asset file name lookup, saving runtime memory and improving loading performance for asset bundles.  
  
 Related topic: [BuildAssetBundleOptions.DisableLoadAssetByFileNameWithExtension](BuildAssetBundleOptions.DisableLoadAssetByFileNameWithExtension.md).
