---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporter-assetBundleName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporter-assetBundleName.html"
source_sha256: 823694a4ee6b8a460d5df324e0c85a39fe0cf69b3b29e0874df901d14b2af82c
---

# [AssetImporter](AssetImporter.md).assetBundleName

## Declaration

```csharp
public string assetBundleName;
```

### Description

Get or set the AssetBundle name.

This property makes it possible to programmatically access the assignment of Assets to AssetBundles, corresponding to the AssetBundle control found at the bottom of the Inspector.
This property is stored in the .meta file for the Asset, and inside the [AssetDatabase](AssetDatabase.md).   
   
Alternatively, AssetBundle contents can also be defined programmatically by filling in an array of [AssetBundleBuild](AssetBundleBuild.md) structures when calling [BuildPipeline.BuildAssetBundles](BuildPipeline.BuildAssetBundles.md).   
   
Additional resources: [AssetBundleBuild.assetBundleName](AssetBundleBuild-assetBundleName.md), [AssetDatabase.GetAssetPathsFromAssetBundle](AssetDatabase.GetAssetPathsFromAssetBundle.md), [AssetDatabase.GetImplicitAssetBundleName](AssetDatabase.GetImplicitAssetBundleName.md).

```csharp
using UnityEditor;
using UnityEngine;

public class AssetBundleNameExample : MonoBehaviour
{
    [MenuItem("Tools/AssetBundleNameExample")]
    static void Example()
    {
        //Get AssetImporter for a specific asset
        var importer = AssetImporter.GetAtPath("Path/To/Your/Asset");
        //Get asset bundle name
        var assetBundleName = importer.assetBundleName;
        
        Debug.Log($"AssetBundleName: {assetBundleName} for: {importer.assetPath}");
        //Set asset bundle name
        importer.assetBundleName = "new_asset_bundle_name";
        //Save and reimport to apply changes
        importer.SaveAndReimport();
        Debug.Log($"Updated AssetBundleName to: {importer.assetBundleName} for: {importer.assetPath}");
    }
}
```
