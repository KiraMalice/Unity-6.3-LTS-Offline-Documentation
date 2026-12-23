---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetBundleBuild-addressableNames.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetBundleBuild-addressableNames.html"
source_sha256: 4804e72cb400a1c51edd08c2d50701f4496c4487cad60a836a67b48a2c9bbf67
---

# [AssetBundleBuild](AssetBundleBuild.md).addressableNames

## Declaration

```csharp
public string[] addressableNames;
```

### Description

Addressable name used to load an asset.

To provide custom addressable names for assets in the bundle, this array needs to be the same size as [AssetBundleBuild.assetNames](AssetBundleBuild-assetNames.md). Each entry in this array will be matched to the asset in assetNames based on index. If the string in a given index in addressableNames is empty, the value in assetNames at the same index is used instead (default behaviour).  
  
Additional resources: [AssetBundle.LoadAsset](AssetBundle.LoadAsset.md)
