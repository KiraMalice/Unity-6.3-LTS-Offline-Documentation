---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporter.SetAssetBundleNameAndVariant.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporter.SetAssetBundleNameAndVariant.html"
source_sha256: 7eaa2dce7a3179c4ccec60af86ac042d5ba20b4f4009c52be37e6e230ced0da1
---

# [AssetImporter](AssetImporter.md).SetAssetBundleNameAndVariant

## Declaration

```csharp
public void SetAssetBundleNameAndVariant(string assetBundleName,
string assetBundleVariant);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assetBundleName | AssetBundle name. |
| assetBundleVariant | AssetBundle variant. |

### Description

Set the AssetBundle name and variant.

```csharp
using UnityEngine;
using UnityEditor;
public class SetAssetBundleNameAndVariant : MonoBehaviour
{
    [MenuItem("Tools/SetAssetBundleNameAndVariantExample")]
    static void Example()
    {
        var importer = AssetImporter.GetAtPath("Path/To/Your/Asset"); 
        var newAssetBundleName = "example_bundle_name";
        var newAssetBundleVariant = "v1";
        
        //Set AssetBundleName and AssetBundleVariant
        importer.SetAssetBundleNameAndVariant(newAssetBundleName, newAssetBundleVariant); 
        Debug.Log($"Set AssetBundleName to {importer.assetBundleName} and AssetBundleVariant to {importer.assetBundleVariant} for: {importer.assetPath}");
    }
}
```
