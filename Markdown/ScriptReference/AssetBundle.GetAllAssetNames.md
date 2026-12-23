---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetBundle.GetAllAssetNames.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetBundle.GetAllAssetNames.html"
source_sha256: 4dfa04cfcb648c52a5bebfc68cd51a9b8962a41e4b14ca5da5a31be48bc1ccb0
---

# [AssetBundle](AssetBundle.md).GetAllAssetNames

## Declaration

```csharp
public string[] GetAllAssetNames();
```

### Description

Return all Asset names in the AssetBundle.

The names are the project-relative path of each Asset file, unless a different name was specified at build time.  
  
 If the AssetBundle contains Scenes this returns an empty string array.  
  
 Additional resources: [AssetBundleBuild.addressableNames](AssetBundleBuild-addressableNames.md)
