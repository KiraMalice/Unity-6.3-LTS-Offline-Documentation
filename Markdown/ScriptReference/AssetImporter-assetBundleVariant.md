---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporter-assetBundleVariant.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporter-assetBundleVariant.html"
source_sha256: 34bb4dd701fea3ae8b5942f6a9a26015e3fe736ff305b855795f103c8e2a5137
---

# [AssetImporter](AssetImporter.md).assetBundleVariant

## Declaration

```csharp
public string assetBundleVariant;
```

### Description

Get or set the AssetBundle variant.

This property has a value when the Asset is assigned to a specific variant of an AssetBundle, and corresponds to the second dropdown of the AssetBundle control found at the bottom of the Inspector.
Its value is stored in the .meta file for the Asset, and inside the [AssetDatabase](AssetDatabase.md).   
   
This property is not used when AssetBundles are being built programmatically with the signature of [BuildPipeline.BuildAssetBundles](BuildPipeline.BuildAssetBundles.md) that accepts an array of [AssetBundleBuild](AssetBundleBuild.md) structures.   
   
Additional resources: [AssetImporter.assetBundleName](AssetImporter-assetBundleName.md), [AssetBundleBuild.assetBundleVariant](AssetBundleBuild-assetBundleVariant.md).

```csharp
using UnityEngine;
using UnityEditor;
public class AssetBundleVariantExample : MonoBehaviour
{
    [MenuItem("Tools/AssetBundleVariantExample")]
    static void Example()
    {
        var importer = AssetImporter.GetAtPath("Path/To/Your/Asset");
        
        //Get asset bundle variant
        var assetBundleVariant = importer.assetBundleVariant;
        
        Debug.Log($"Asset bundle variant: {assetBundleVariant} for {importer.assetPath}");
        //Set asset bundle variant
        importer.assetBundleVariant = "new_asset_bundle_variant";
        //Save and reimport to apply changes
        importer.SaveAndReimport();
        Debug.Log($"Updated AssetBundleVariant to: {importer.assetBundleVariant} for: {importer.assetPath}");
    }
}
```
