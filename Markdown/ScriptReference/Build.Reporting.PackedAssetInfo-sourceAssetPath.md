---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Reporting.PackedAssetInfo-sourceAssetPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Reporting.PackedAssetInfo-sourceAssetPath.html"
source_sha256: 018accc4a92c2cfb7b5e776af754376cd5cdabf3ac9a2caa48f6dbbb32e24584
---

# [PackedAssetInfo](Build.Reporting.PackedAssetInfo.md).sourceAssetPath

## Declaration

```csharp
public string sourceAssetPath;
```

### Description

The file path to the source Asset that the build process used to generate the Packed Asset, relative to the Project directory.

Note: the same path may be repeated many times in the PackedAssets array, because PackedAssets track objects, and a single Asset can contain many objects.  
  
Note: Some packed Assets might not have a source Asset. For example a Sprite Atlas that is generated at build time. Also, AssetBundles contain generated objects that do not come from any source asset, e.g. the [AssetBundleManifest](AssetBundleManifest.md).
