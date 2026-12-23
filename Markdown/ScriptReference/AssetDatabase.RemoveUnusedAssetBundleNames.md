---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.RemoveUnusedAssetBundleNames.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.RemoveUnusedAssetBundleNames.html"
source_sha256: d9fb0262b2931f2d8f36c402f8475056414915d79e6271d152d2ce3b15aec5a7
---

# [AssetDatabase](AssetDatabase.md).RemoveUnusedAssetBundleNames

## Declaration

```csharp
public static void RemoveUnusedAssetBundleNames();
```

### Description

Remove all the unused AssetBundle names in the Asset Database.

```csharp
using System.Linq;
using UnityEngine;
using UnityEditor;

public class AssetDatabaseExamples : MonoBehaviour
{
    [MenuItem("AssetDatabase/Remove Unused Asset Bundles")]
    static void FindAndRemoveUnusedAssetBundles()
    {
        var unusedBundles = AssetDatabase.GetUnusedAssetBundleNames();
        var unusedAssetBundleString = "";

        //Add all except the last Asset Bundle name into the Unused Asset Bundle String with a comma at the end
        for (var i = 0; i < unusedBundles.Length - 1; i++)
        {
            unusedAssetBundleString += unusedBundles[i] + ", ";
        }
        //Add the last string without a comma
        unusedAssetBundleString += unusedBundles.Last();
        //Remove the asset bundles from the editor
        AssetDatabase.RemoveUnusedAssetBundleNames();
        Debug.Log($"Removed Asset Bundles: {unusedAssetBundleString}.");
    }
}
```
