---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetBundleBuild-assetBundleVariant.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetBundleBuild-assetBundleVariant.html"
source_sha256: e65e85f85af5efb4deebcbdbf78fe8438f34b38c7f8654a98ef28f27c8f1f76e
---

# [AssetBundleBuild](AssetBundleBuild.md).assetBundleVariant

## Declaration

```csharp
public string assetBundleVariant;
```

### Description

AssetBundle variant.

When specified, this property is converted to lowercase and appended, like a file extension, to the assetBundleName property to build the complete AssetBundle filename.  
   
AssetBundle variants are used to achieve virtual assets in AssetBundles. Each AssetBundle with the same assetBundleName property will have the same internal IDs for equivalent Objects.
For example one variant may contain high resolution images and the other could have matching images at a lower resolution. Other AssetBundles can reference the images, and depending on which
variant is loaded, those will resolve to either high or low resolution equivalents.   
To function correctly, each variant of an AssetBundle should have a matching list of assets.   
Additional resources: [AssetImporter.assetBundleVariant](AssetImporter-assetBundleVariant.md).
