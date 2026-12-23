---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.GetUnusedAssetBundleNames.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.GetUnusedAssetBundleNames.html"
source_sha256: 3eff3c0700b542c4fbcdd0c5fb011655f6f88e6c5f8e2d8315a7a7895be91664
---

# [AssetDatabase](AssetDatabase.md).GetUnusedAssetBundleNames

## Declaration

```csharp
public static string[] GetUnusedAssetBundleNames();
```

### Returns

**string[]**
Returns any unused AssetBundle names in the Asset Database.

### Description

Obtains any unused AssetBundle names in the Asset Database.

```csharp
using System.Linq;
using UnityEngine;
using UnityEditor;

public class AssetDatabaseExamples : MonoBehaviour
{
    [MenuItem("AssetDatabase/Check For Unused Asset Bundles")]
    static void FindUnusedAssetBundles()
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
        Debug.Log($"Unused Asset Bundles: {unusedAssetBundleString}.");
    }
}
```
