---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuildAssetBundleOptions.DisableLoadAssetByFileNameWithExtension.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuildAssetBundleOptions.DisableLoadAssetByFileNameWithExtension.html"
source_sha256: fde0c9ca93d5660b7dd672ab3102cccb4831799563ebd5d812440178327721a8
---

# [BuildAssetBundleOptions](BuildAssetBundleOptions.md).DisableLoadAssetByFileNameWithExtension

## Declaration

```csharp

```

### Description

Prevents loading assets from Asset Bundles using the file name with its extension.

By default, Asset Bundles support three methods to look up the same asset: full asset path, asset file name, and asset file name with extension. The full path is serialized into Asset Bundles, whereas the file name and the file name with extension are generated when an Asset Bundle is loaded from a file.  
  
 For example, "Assets/Prefabs/Player.prefab", "Player", and "Player.prefab" are different ways to reference the same asset.  
  
 Selecting this option sets a flag on Asset Bundles to prevent creating the asset file name with extension lookup, helping conserve runtime memory and improving loading performance for asset bundles.  
  
 Related topic: [BuildAssetBundleOptions.DisableLoadAssetByFileName](BuildAssetBundleOptions.DisableLoadAssetByFileName.md).
