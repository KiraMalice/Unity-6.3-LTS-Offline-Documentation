---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetBundleBuild-assetNames.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetBundleBuild-assetNames.html"
source_sha256: 4d9fff9b643488aa0adcd34035cb16b1033d9b827fbb5497ad15a3b40204db8d
---

# [AssetBundleBuild](AssetBundleBuild.md).assetNames

## Declaration

```csharp
public string[] assetNames;
```

### Description

Asset names which belong to the given AssetBundle.

Please use the asset path relative to the project folder, for example "Assets/MyPrefab.prefab".  
  
An AssetBundle can contain either Scene files or Asset files, but not a mix of the two.  
  
This same path is used to retrieve assets from a loaded AssetBundle, for example with [AssetBundle.LoadAsset](AssetBundle.LoadAsset.md), unless an alternative name has been specified in [AssetBundleBuild.addressableNames](AssetBundleBuild-addressableNames.md).
