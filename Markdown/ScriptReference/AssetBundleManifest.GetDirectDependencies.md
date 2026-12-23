---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetBundleManifest.GetDirectDependencies.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetBundleManifest.GetDirectDependencies.html"
source_sha256: 5cd1b39ac9b71faa86f8c2f519fe41cf56a7f7d806f472807ee17e6a803f09cc
---

# [AssetBundleManifest](AssetBundleManifest.md).GetDirectDependencies

## Declaration

```csharp
public string[] GetDirectDependencies(string assetBundleName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assetBundleName | Name of the asset bundle. |

### Returns

**string[]**
Array of asset bundle names this asset bundle depends on.

### Description

Get the direct dependent AssetBundles for the given AssetBundle.
